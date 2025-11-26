const int PINES_SALA_DECENAS[] = {13, 12, 11, 10};
const int PINES_SALA_UNIDADES[] = {9, 8, 7, 6};
const int PINES_CUARTO_DECENAS[] = {5, 4, 3, A0};
const int PINES_CUARTO_UNIDADES[] = {A2, A3, A4, A5};

int clima_sala_temp = 18;
int clima_cuarto_temp = 18;

const int DISPLAY_OFF_VALUE = 0;

void setup() {
  Serial.begin(9600);
  
  for (int i = 0; i < 4; i++) {
    pinMode(PINES_SALA_DECENAS[i], OUTPUT);
    pinMode(PINES_SALA_UNIDADES[i], OUTPUT);
    pinMode(PINES_CUARTO_DECENAS[i], OUTPUT);
    pinMode(PINES_CUARTO_UNIDADES[i], OUTPUT);
  }

  showNumber(DISPLAY_OFF_VALUE, PINES_SALA_DECENAS, PINES_SALA_UNIDADES);
  showNumber(DISPLAY_OFF_VALUE, PINES_CUARTO_DECENAS, PINES_CUARTO_UNIDADES);
}

void loop() {
  if (Serial.available() > 0) {
    String command_string = Serial.readStringUntil('\n');
    processCommand(command_string);
  }
}

void processCommand(String command_string) {
  int firstComma = command_string.indexOf(',');
  int secondComma = command_string.indexOf(',', firstComma + 1);

  String action = command_string.substring(0, firstComma);
  String place = command_string.substring(firstComma + 1, secondComma);
  String value_str = command_string.substring(secondComma + 1);
  int value = -1;
  if (value_str.length() > 0) {
    value = value_str.toInt();
  }
  
  Serial.print("Action: "); Serial.print(action);
  Serial.print(" | Place: "); Serial.print(place);
  Serial.print(" | Value: "); Serial.println(value);

  if (action.equals("apaga")) {
    if (place.equals("sala")) {
      showNumber(DISPLAY_OFF_VALUE, PINES_SALA_DECENAS, PINES_SALA_UNIDADES);
    } else if (place.equals("cuarto")) {
      showNumber(DISPLAY_OFF_VALUE, PINES_CUARTO_DECENAS, PINES_CUARTO_UNIDADES);
    }
  } else if (action.equals("enciende")) {
    if (place.equals("sala")) {
      showNumber(clima_sala_temp, PINES_SALA_DECENAS, PINES_SALA_UNIDADES);
    } else if (place.equals("cuarto")) {
      showNumber(clima_cuarto_temp, PINES_CUARTO_DECENAS, PINES_CUARTO_UNIDADES);
    }
  } else if (action.equals("establece") && value != -1) {
    if (place.equals("sala")) {
      clima_sala_temp = value;
      showNumber(clima_sala_temp, PINES_SALA_DECENAS, PINES_SALA_UNIDADES);
    } else if (place.equals("cuarto")) {
      clima_cuarto_temp = value;
      showNumber(clima_cuarto_temp, PINES_CUARTO_DECENAS, PINES_CUARTO_UNIDADES);
    }
  } else if (action.equals("incrementa") && value != -1) {
    if (place.equals("sala")) {
      clima_sala_temp += value;
      showNumber(clima_sala_temp, PINES_SALA_DECENAS, PINES_SALA_UNIDADES);
    } else if (place.equals("cuarto")) {
      clima_cuarto_temp += value;
      showNumber(clima_cuarto_temp, PINES_CUARTO_DECENAS, PINES_CUARTO_UNIDADES);
    }
  } else if (action.equals("disminuye") && value != -1) {
    if (place.equals("sala")) {
      clima_sala_temp -= value;
      showNumber(clima_sala_temp, PINES_SALA_DECENAS, PINES_SALA_UNIDADES);
    } else if (place.equals("cuarto")) {
      clima_cuarto_temp -= value;
      showNumber(clima_cuarto_temp, PINES_CUARTO_DECENAS, PINES_CUARTO_UNIDADES);
    }
  }
}

void showNumber(int number, const int decPins[], const int uniPins[]) {
  int units = number % 10;
  int tens = number / 10;
  
  showDigit(tens, decPins);
  showDigit(units, uniPins);
}

void showDigit(int digit, const int pins[]) {
  digitalWrite(pins[0], (digit >> 3) & 1);
  digitalWrite(pins[1], (digit >> 2) & 1);
  digitalWrite(pins[2], (digit >> 1) & 1);
  digitalWrite(pins[3], (digit >> 0) & 1);
}