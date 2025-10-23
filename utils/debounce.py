import threading

class Debouncer:
    """Debounce utility for delaying function execution"""
    
    def __init__(self, delay=5.0):
        self.delay = delay
        self.timer = None
        self.callback = None
    
    def debounce(self, callback):
        """Schedule callback to execute after delay, cancelling previous calls"""
        if self.timer is not None:
            self.timer.cancel()
        
        self.callback = callback
        self.timer = threading.Timer(self.delay, self._execute)
        self.timer.start()
    
    def _execute(self):
        """Execute the callback"""
        if self.callback:
            try:
                self.callback()
            except Exception as e:
                print(f"Debouncer error: {e}")
        self.timer = None
    
    def cancel(self):
        """Cancel pending callback"""
        if self.timer is not None:
            self.timer.cancel()
            self.timer = None
