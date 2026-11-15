#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);

String RoadName = "Ruaka Road";
String ScrollText = "";

unsigned long PreviousScrollTime = 0;
const unsigned long ScrollInterval = 550;
// RFID CARD Digits


//testing
unsigned long PreviousRoadscoreChangeTime = 0;
const unsigned long RandomRoadscoreInterval = 10000;

int ScrollPosition = 0;
int RoadScore = 100;

// Track previously displayed values
int PreviousDisplayedScore = -1;
String PreviousDisplayedStatus = "";
String PreviousDisplayedText = "";

void UpdateRoadName() {
  int quick_thing = random(1, 5);

  switch (quick_thing) {
    case 1:
      RoadName = "Ruaka Road";
      break;

    case 2:
      RoadName = "Kiambu Road";
      break;

    case 3:
      RoadName = "Nairobi Road";
      break;

    case 4:
      RoadName = "Kenya Road 123 At 2023";
      break;
  }

  // Rebuild scrolling text only when road name changes
  ScrollText = RoadName + "     Road Name: " + RoadName + "     ";
  ScrollPosition = 0;
  PreviousDisplayedText = "";
}

void setup() {
  lcd.init();
  lcd.backlight();

  randomSeed(analogRead(A0));

  ScrollText = RoadName + "     Road Name: " + RoadName + "     ";
}

void loop() {

  unsigned long CurrentTime = millis();

  // Random testing data
  if (CurrentTime - PreviousRoadscoreChangeTime >= RandomRoadscoreInterval) {

    PreviousRoadscoreChangeTime = CurrentTime;

    RoadScore = random(1, 101);

    UpdateRoadName();
  }

  String RoadStatus;

  if (RoadScore >= 70) {
    RoadStatus = "Good";
  }
  else if (RoadScore >= 50) {
    RoadStatus = "Normal";
  }
  else {
    RoadStatus = "Unsafe";
  }

  // Update score only when changed
  if (RoadScore != PreviousDisplayedScore) {

    lcd.setCursor(0, 0);
    lcd.print("Score:");
    lcd.print("         ");

    lcd.setCursor(6, 0);
    lcd.print(RoadScore);
    lcd.print("    ");

    PreviousDisplayedScore = RoadScore;
  }

  // Update status only when changed
  if (RoadStatus != PreviousDisplayedStatus) {

    lcd.setCursor(10, 0);
    lcd.print("      ");

    lcd.setCursor(10, 0);
    lcd.print(RoadStatus);

    PreviousDisplayedStatus = RoadStatus;
  }

  // Non-blocking scrolling
  if (CurrentTime - PreviousScrollTime >= ScrollInterval) {

    PreviousScrollTime = CurrentTime;

    String DisplayText = "                ";

    for (int i = 0; i < 16; i++) {

      int TextIndex = ScrollPosition + i;

      if (TextIndex < ScrollText.length()) {
        DisplayText[i] = ScrollText[TextIndex];
      }
    }

    // Update LCD only if text has changed
    if (DisplayText != PreviousDisplayedText) {

      lcd.setCursor(0, 1);
      lcd.print(DisplayText);

      PreviousDisplayedText = DisplayText;
    }

    ScrollPosition++;

    if (ScrollPosition >= ScrollText.length()) {
      ScrollPosition = 0;
    }
  }

  // LoRa receiver code will go here
}