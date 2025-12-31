#include <SPI.h>
#include <LoRa.h>
#include <TinyGPS++.h>
#include <SoftwareSerial.h>

// Define the pins for SoftwareSerial communication with the GPS
#define RX_PIN 4   // GPS module TX to Arduino RX (pin 4)
#define TX_PIN 3   // GPS module RX to Arduino TX (pin 3) - optional, but not necessary if only receiving data

// LoRa pins
#define SS_PIN   10    // Chip Select pin (CS)
#define RST_PIN  9     // Reset pin
#define DIO0_PIN 2     // DIO0 pin

// Create SoftwareSerial object for GPS module communication
SoftwareSerial ss(RX_PIN, TX_PIN);

// Create TinyGPS++ object
TinyGPSPlus gps;

// Function to send GPS data via LoRa
void sendGPSData(float latitude, float longitude) {
  LoRa.beginPacket();
  LoRa.print("Latitude: ");
  LoRa.print(latitude, 6);  // Send latitude with 6 decimal places
  LoRa.print(" Longitude: ");
  LoRa.print(longitude, 6);  // Send longitude with 6 decimal places
  LoRa.endPacket();
  Serial.println("Sent GPS data via LoRa!");
}

void setup() {
  // Start serial communication for debugging
  Serial.begin(9600);
  while (!Serial);

  // Initialize LoRa module
  if (!LoRa.begin(915E6)) {  // 915 MHz frequency (change this if needed)
    Serial.println("LoRa initialization failed!");
    while (1);
  }
  Serial.println("LoRa Initialization successful!");

  // Start SoftwareSerial communication for GPS module
  ss.begin(9600);
  Serial.println("GPS module is ready!");
}

void loop() {
  // Check if data is available from the GPS module
  while (ss.available() > 0) {
    gps.encode(ss.read());  // Feed data to TinyGPS++ library for parsing
    
    // Once a valid location is found, send it via LoRa
    if (gps.location.isUpdated()) {
      // Get latitude and longitude from the GPS
      float latitude = gps.location.lat();
      float longitude = gps.location.lng();
      
      // Print GPS data to Serial Monitor
      Serial.print("Latitude: ");
      Serial.print(latitude, 6);  // 6 decimal places
      Serial.print(" Longitude: ");
      Serial.println(longitude, 6);  // 6 decimal places

      // Send GPS data via LoRa
      sendGPSData(latitude, longitude);
    }
  }
}