from aisd_msgs.srv import Speak
from gtts import gTTS
from pydub.playback import play
import io

import rclpy
from rclpy.node import Node


class Speaak(Node):

    def __init__(self):
        super().__init__('speak')
        self.srv = self.create_service(Speak, 'speak', self.speak_callback)

    def speak_callback(self, request, response):

        with io.BytesIO() as f:
            gTTS(text=request.words, lang='en').write_to_fp(f)
            f.seek(0)
            song = AudioSegment.from_file(f, format="mp3")
            play(song)
            response.success = "OK"
            return response


def main():
    rclpy.init()

    speaak = Speaak()

    rclpy.spin(speaak)

    rclpy.shutdown()


if __name__ == '__main__':
    main()