from pipecat.processors.frame_processor import FrameProcessor
from pipecat.frames.frames import Frame, TranscriptionFrame

class KeywordProcessor(FrameProcessor):
    def __init__(self, keywords: dict[str, str]):
        super().__init__()
        # keywords = {"hmm": "Take your time.", "okay": "Got it, moving on."}
        self._keywords = keywords

    async def process_frame(self, frame: Frame, direction):
        await super().process_frame(frame, direction)

        if isinstance(frame, TranscriptionFrame):
            text = frame.text.lower().strip()
            for keyword, response in self._keywords.items():
                if keyword in text:
                    # Log the keyword detection
                    from loguru import logger
                    logger.info(f"Keyword detected: '{keyword}' in '{text}'")
                    # Still pass the frame through — let LLM handle it
                    # Or you could modify frame.text here before passing it

        await self.push_frame(frame, direction)
