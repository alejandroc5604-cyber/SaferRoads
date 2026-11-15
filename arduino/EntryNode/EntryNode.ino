#include <SPI.h>
#include <MFRC522.h>
#include <ArduinoJson.h>

#define RST_PIN   9     // Configurable, see typical pin layout above
#define SS_PIN    10    // Configurable, see typical pin layout above

MFRC522 mfrc522(SS_PIN, RST_PIN);  // Create MFRC522 instance

void setup() {
  Serial.begin(9600);   // Initialize serial communications with the PC
  while (!Serial);      // Do nothing if no serial port is opened
  Serial.println("Starting...");
  
  SPI.begin();          // Init SPI bus
  mfrc522.PCD_Init();   // Init MFRC522 card
}

void loop() {
  // Reset the loop if no new card present on the sensor/reader. This saves entire process when idle.
  if ( ! mfrc522.PICC_IsNewCardPresent()) {
    return;
  }

  // Select one of the cards
  if ( ! mfrc522.PICC_ReadCardSerial()) {
    return;
  }

  // Convert the UID bytes to a readable hex string
  String uidString = "";
  for (byte i = 0; i < mfrc522.uid.size; i++) {
    if (mfrc522.uid.uidByte[i] < 0x10) {
      uidString += "0"; // Keep leading zero for formatting
    }
    uidString += String(mfrc522.uid.uidByte[i], HEX);
  }
  uidString.toUpperCase();

  // Create the JSON payload
  JsonDocument doc;
  doc["event"] = "scan";
  doc["card_uid"] = uidString;

  // Print the JSON string to the Serial Monitor
  serializeJson(doc, Serial);
  Serial.println(); // Send a newline character to mark the end of the JSON object

  // Halt PICC (stops the card from constantly re-reading if held in place)
  mfrc522.PICC_HaltA();
  // Stop encryption on PCD
  mfrc522.PCD_StopCrypto1();
  
  delay(1000); // Debounce delay so it doesn't instantly double-scan
}
