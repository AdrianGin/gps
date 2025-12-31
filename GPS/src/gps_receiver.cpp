#include <SPI.h>
#include <LoRa.h>

#define SS_PIN   10    // Chip Select pin (CS)
#define RST_PIN  9     // Reset pin
#define DIO0_PIN 2     // DIO0 pin

void setup() {
  // Start serial communication for debugging
  Serial.begin(9600);
  while (!Serial);

  // Initialize LoRa module
  if (!LoRa.begin(915E6)) {  // 915 MHz frequency (change this if needed)
    Serial.println("LoRa initialization failed!");
    while (1);
  }
  Serial.println("LoRa Receiver is ready!");
}

void loop() {
  // Check if there is an incoming LoRa packet
  int packetSize = LoRa.parsePacket();
  if (packetSize) {
    // Read the incoming message
    String message = "";
    while (LoRa.available()) {
      message += (char)LoRa.read();
    }
    // Print the received GPS data
    Serial.print("Received: ");
    Serial.println(message);
  }
}