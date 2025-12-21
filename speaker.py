import pyttsx3
import threading
import queue
import pythoncom

class Speaker:
    def __init__(self):
        self.queue = queue.Queue()
        self.running = True
        self.thread = threading.Thread(target=self._worker, daemon=True)
        self.thread.start()

    def _worker(self):
        """Worker thread that handles TTS operations securely."""
        try:
            import pythoncom
            pythoncom.CoInitialize()

            while self.running:
                try:
                    text = self.queue.get(timeout=1)
                    if text is None:
                        break
                    
                    print(f"[Jarvis]: {text}")
                    
                    # Re-initialize engine per utterance to avoid driver hang
                    engine = pyttsx3.init()
                    engine.setProperty("rate", 170)
                    
                    # Set voice (optional optimization: cache voice ID if too slow)
                    voices = engine.getProperty("voices")
                    for voice in voices:
                        if "zira" in voice.name.lower():
                            engine.setProperty("voice", voice.id)
                            break
                            
                    engine.say(text)
                    engine.runAndWait()
                    
                    # Explicitly clean up
                    del engine
                    
                    self.queue.task_done()
                except queue.Empty:
                    continue
                except Exception as e:
                    print(f"[Speaker] Error in worker loop: {e}")

        except Exception as e:
            print("[Speaker] TTS initialization failed:", e)
        finally:
            try:
                pythoncom.CoUninitialize()
            except:
                pass

    def speak(self, text: str):
        """Add text to the speech queue."""
        if text:
            self.queue.put(text)

    def shutdown(self):
        """Stop the worker thread gracefully."""
        self.running = False
        self.queue.put(None)
        if self.thread.is_alive():
            self.thread.join(timeout=4)
