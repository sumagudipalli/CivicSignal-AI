
import speech_recognition as sr


def convert_speech_to_text(language="en-IN"):

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:

            print("Listening... Speak now.")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=15
            )

        text = recognizer.recognize_google(
            audio,
            language=language
        )

        return text

    except sr.WaitTimeoutError:
        return "No speech detected. Please try again."

    except sr.UnknownValueError:
        return "Could not understand the speech. Please try again."

    except sr.RequestError:
        return "Speech recognition service is unavailable."

    except Exception as error:
        return f"Microphone error: {error}"



