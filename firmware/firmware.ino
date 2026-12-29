// Room Sense: classic ESP32 (WROOM-32). Lists nearby radios, then streams WiFi CSI from YOUR router.
// Host commands (one line): "SCAN"  |  "JOIN\t<ssid>\t<password>"  |  "LISTEN\t<channel>"   The password stays in RAM only.
// Output: N = network, B = Bluetooth device, C = CSI amplitudes + checksum, R = beacon strength, S = status. Names are hex: they are untrusted text.
#include <WiFi.h>
#include <BLEDevice.h>
#include "esp_wifi.h"
#include "ping/ping_sock.h"

static const int CSI_BYTES = 128;   // 64 LLTF subcarriers x (imag, real)
struct Frame { uint32_t ms; int8_t rssi; int8_t data[CSI_BYTES]; };
static QueueHandle_t frames;
static uint8_t routerMac[6];
static bool bleDone = false;
struct Beacon { uint32_t ms; int8_t rssi; uint8_t rate; uint8_t mac[6]; };
static QueueHandle_t beacons;
static volatile bool listening = false;      // no-password mode: strength of the public beacons access points broadcast
static esp_ping_handle_t pinger = nullptr;

static void printHex(const uint8_t *p, size_t n) {
  static const char d[] = "0123456789abcdef";
  char out[2 * CSI_BYTES + 1];
  if (n > CSI_BYTES) n = CSI_BYTES;
  for (size_t i = 0; i < n; i++) { out[2 * i] = d[p[i] >> 4]; out[2 * i + 1] = d[p[i] & 15]; }
  out[2 * n] = 0;
  Serial.print(out);
}

// Runs in the WiFi task: copy and leave.
static void onCsi(void *, wifi_csi_info_t *info) {
  if (!info || !info->buf || info->len < CSI_BYTES) return;
  if (memcmp(info->mac, routerMac, 6) != 0) return;   // only our own router's frames
  Frame f;
  f.ms = millis();
  f.rssi = info->rx_ctrl.rssi;
  memcpy(f.data, info->buf, CSI_BYTES);
  xQueueSend(frames, &f, 0);                          // full queue = drop, never block WiFi
}

static bool startCsi() {
  wifi_csi_config_t c = {};
  c.lltf_en = true;                                    // 20 MHz legacy training field: same layout every frame
  c.channel_filter_en = false;                         // keep subcarriers independent
  return esp_wifi_set_csi_config(&c) == ESP_OK
      && esp_wifi_set_csi_rx_cb(onCsi, nullptr) == ESP_OK
      && esp_wifi_set_csi(true) == ESP_OK;
}

static void stopSensing() {
  esp_wifi_set_csi(false);
  esp_wifi_set_promiscuous(false);
  if (pinger) { esp_ping_stop(pinger); esp_ping_delete_session(pinger); pinger = nullptr; }
  listening = false;
}

// Beacons only (0x80): nobody's traffic is looked at.
static void onPacket(void *buf, wifi_promiscuous_pkt_type_t type) {
  const wifi_promiscuous_pkt_t *p = (const wifi_promiscuous_pkt_t *)buf;
  if (type != WIFI_PKT_MGMT || p->rx_ctrl.sig_len < 24 || p->payload[0] != 0x80) return;
  Beacon b = { (uint32_t)millis(), (int8_t)p->rx_ctrl.rssi, (uint8_t)p->rx_ctrl.rate, {} };
  memcpy(b.mac, p->payload + 16, 6);
  xQueueSend(beacons, &b, 0);
}

static void listen(int ch) {
  stopSensing();
  WiFi.disconnect();
  xQueueReset(beacons);
  wifi_promiscuous_filter_t f = { .filter_mask = WIFI_PROMIS_FILTER_MASK_MGMT };
  listening = ch >= 1 && ch <= 13
           && esp_wifi_set_promiscuous_filter(&f) == ESP_OK
           && esp_wifi_set_promiscuous_rx_cb(onPacket) == ESP_OK
           && esp_wifi_set_promiscuous(true) == ESP_OK
           && esp_wifi_set_channel(ch, WIFI_SECOND_CHAN_NONE) == ESP_OK;
  Serial.println(listening ? "S,listening" : "S,listen_failed");
}

static void sendChecked(const char *line) {
  uint8_t sum = 0;
  for (const char *c = line; *c; c++) sum += *c;
  Serial.printf("%s,%02x\n", line, sum);
}

static void scan() {
  if (listening) stopSensing();
  Serial.println("S,scanning_wifi");
  int n = WiFi.scanNetworks(false, true);
  if (n < 0) { Serial.println("S,scan_failed"); return; }
  for (int i = 0; i < n; i++) {
    String s = WiFi.SSID(i);
    Serial.printf("N,%d,%d,%d,%s,", (int)WiFi.RSSI(i), (int)WiFi.channel(i), WiFi.encryptionType(i) == WIFI_AUTH_OPEN ? 1 : 0, WiFi.BSSIDstr(i).c_str());
    printHex((const uint8_t *)s.c_str(), s.length());
    Serial.println();
  }
  WiFi.scanDelete();
  if (!bleDone) {                                      // once per boot: BLE memory is released for CSI
    Serial.println("S,scanning_bluetooth");
    BLEDevice::init("");
    BLEScan *b = BLEDevice::getScan();
    b->setActiveScan(false);                           // listen only
    BLEScanResults *r = b->start(6, false);
    for (int i = 0; r && i < r->getCount(); i++) {
      BLEAdvertisedDevice d = r->getDevice(i);
      String nm = d.haveName() ? String(d.getName().c_str()) : String("");
      Serial.printf("B,%d,%s,", d.getRSSI(), d.getAddress().toString().c_str());
      printHex((const uint8_t *)nm.c_str(), nm.length());
      Serial.println();
    }
    b->clearResults();
    BLEDevice::deinit(true);
    bleDone = true;
  }
  Serial.println("S,scan_done");
}

static void join(const String &ssid, const String &pass) {
  Serial.println("S,joining");
  stopSensing();
  WiFi.disconnect();
  WiFi.begin(ssid.c_str(), pass.length() ? pass.c_str() : nullptr);
  uint32_t t0 = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - t0 < 20000) delay(100);
  if (WiFi.status() != WL_CONNECTED) { WiFi.disconnect(); Serial.println("S,join_failed"); return; }
  WiFi.setSleep(false);
  memcpy(routerMac, WiFi.BSSID(), 6);

  bool ok = startCsi();

  // Ping our own router 40x/s so there is a steady stream of replies to measure.
  esp_ping_config_t p = ESP_PING_DEFAULT_CONFIG();
  IPAddress gw = WiFi.gatewayIP();
  p.target_addr.type = IPADDR_TYPE_V4;
  p.target_addr.u_addr.ip4.addr = (uint32_t)gw;
  p.count = ESP_PING_COUNT_INFINITE;
  p.interval_ms = 25;
  p.timeout_ms = 500;
  esp_ping_callbacks_t cb = {};
  ok = ok && esp_ping_new_session(&p, &cb, &pinger) == ESP_OK && esp_ping_start(pinger) == ESP_OK;
  Serial.println(ok ? "S,streaming" : "S,csi_failed");
}

void setup() {
  Serial.setTxBufferSize(4096);
  Serial.begin(115200);                                // faster rates dropped data on this board
  frames = xQueueCreate(24, sizeof(Frame));
  beacons = xQueueCreate(64, sizeof(Beacon));
  WiFi.persistent(false);
  WiFi.mode(WIFI_STA);
  WiFi.setAutoReconnect(true);
  Serial.println("\nS,ready");
}

void loop() {
  static String line;
  while (Serial.available()) {
    char ch = Serial.read();
    if (ch != '\n') { if (ch != '\r' && line.length() < 160) line += ch; continue; }
    if (line == "SCAN") scan();
    else if (line.startsWith("LISTEN\t")) listen(line.substring(7).toInt());
    else if (line == "HELLO") Serial.println("S,ready");
    else if (line.startsWith("JOIN\t")) {
      int t = line.indexOf('\t', 5);
      if (t > 0) join(line.substring(5, t), line.substring(t + 1));
    }
    line = "";
  }
  Beacon b;
  while (listening && xQueueReceive(beacons, &b, 0)) {
    char out[64];
    snprintf(out, sizeof out, "R,%lu,%d,%u,%02X:%02X:%02X:%02X:%02X:%02X", (unsigned long)b.ms, b.rssi, b.rate, b.mac[0], b.mac[1], b.mac[2], b.mac[3], b.mac[4], b.mac[5]);
    sendChecked(out);
  }
  Frame f;
  if (xQueueReceive(frames, &f, pdMS_TO_TICKS(10))) {
    // Amplitude x8 as 3 hex digits, skipping guard/DC bins and the first 4 bytes the ESP32 may corrupt.
    static char out[220];
    int n = snprintf(out, sizeof out, "C,%lu,%d,", (unsigned long)f.ms, f.rssi);
    for (int k = 2; k < 64; k++) {
      if (k == 27) k = 38;
      int a = (int)lroundf(8 * hypotf(f.data[2 * k], f.data[2 * k + 1]));
      n += snprintf(out + n, sizeof out - n, "%03x", a);
    }
    sendChecked(out);
  }
}
