import sys, os
from vosk import Model, KaldiRecognizer
import pyaudio, serial
from word2number_es import w2n

ACTIONS = {'enciende', 'apaga', 'establece', 'incrementa', 'disminuye'}
SUBJECTS = {'clima'}
PLACES = {'sala', 'cuarto'}

SERIAL_PORT = 'COM4'
BAUD_RATE = 9600
try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    print(f"Connected to Arduino on {SERIAL_PORT}")
except serial.SerialException as e:
    print(f"Could not open serial port {SERIAL_PORT}: {e}", file=sys.stderr)
    sys.exit(1)

def processResult(string):
    command = string[14:-3] #Filter out vosk extra characters
    if command:
        print(f'I recognized: {command}')
        recognizeCommand(command)
    else:
        print("No command recognized", file=sys.stderr)

def recognizeCommand(command):
    words = command.split()
    tokens = {
        'ACTION': None,
        'SUBJECT': None,
        'PLACE': None,
        'VALUE': None,
    }

    joinedNumbers = False

    for word in words:
        if word in ACTIONS:
            tokens['ACTION'] = word
        elif word in SUBJECTS:
            tokens['SUBJECT'] = word
        elif word in PLACES:
            tokens['PLACE'] = word
        else:
            try:
                num = w2n.word_to_num(word)
                if joinedNumbers:
                    tokens['VALUE'] += num
                else:
                    tokens['VALUE'] = num
                    joinedNumbers = True
            except ValueError:
                pass

    validateCommand(tokens)


def validateCommand(tokens):
    valid = True
    if not tokens['ACTION'] or not tokens['SUBJECT'] or not tokens['PLACE']:
        print("Missing parameters", file=sys.stderr)
        valid = False
    if tokens['ACTION'] == 'incrementa' or tokens['ACTION'] == 'disminuye' or tokens['ACTION'] == 'establece':
        if not tokens['VALUE']:
            print("Expected a value for the given command", file=sys.stderr)
            valid = False

    if valid:
        print("Valid command:", tokens)
        sendCommand(tokens)


def sendCommand(tokens):
    action = tokens['ACTION']
    place = tokens['PLACE']
    value = tokens['VALUE'] if tokens['VALUE'] is not None else ''

    commandString = f"{action},{place},{value}\n"
    print(f"Sending to Arduino: {commandString.strip()}")
    ser.write(commandString.encode('utf-8'))


if __name__ == '__main__':
    if not os.path.exists("model"):
        print('models does not exist')
        sys.exit(1)

    model = Model('model')
    recognizer = KaldiRecognizer(model, 16000)

    mic = pyaudio.PyAudio()
    stream = mic.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=800)
    stream.start_stream()

    print('Listening...')

    while True:
        data = stream.read(4000)

        if recognizer.AcceptWaveform(data):
            result = recognizer.Result()
            processResult(result)
        else:
            pass
            # partial_result = recognizer.PartialResult()
            # print(partial.result)