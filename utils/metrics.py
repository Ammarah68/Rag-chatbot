import time
from typing import Dict, Optional
from datetime import datetime
import threading

# Thread-safe metrics storage
_metrics_lock = threading.Lock()
_request_metrics = {
    'total_requests': 0,
    'total_errors': 0,
    'total_processing_time': 0.0,
    'avg_processing_time': 0.0,
    'last_request_time': None
}


class MetricsTracker:
    """Class to track API metrics"""

    @staticmethod
    def record_request(process_time: float, is_error: bool = False):
        """Record a request with its processing time"""
        with _metrics_lock:
            _request_metrics['total_requests'] += 1
            _request_metrics['total_processing_time'] += process_time
            _request_metrics['avg_processing_time'] = (
                _request_metrics['total_processing_time'] / _request_metrics['total_requests']
            )
            _request_metrics['last_request_time'] = datetime.now()

            if is_error:
                _request_metrics['total_errors'] += 1

    @staticmethod
    def get_metrics() -> Dict:
        """Get current metrics"""
        with _metrics_lock:
            return _request_metrics.copy()

    @staticmethod
    def reset_metrics():
        """Reset all metrics to zero"""
        with _metrics_lock:
            _request_metrics['total_requests'] = 0
            _request_metrics['total_errors'] = 0
            _request_metrics['total_processing_time'] = 0.0
            _request_metrics['avg_processing_time'] = 0.0
            _request_metrics['last_request_time'] = None


def track_processing_time():
    """Decorator to track processing time of functions"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            start_time = time.time()
            try:
                result = func(*args, **kwargs)
                processing_time = time.time() - start_time
                MetricsTracker.record_request(processing_time, is_error=False)
                return result
            except Exception as e:
                processing_time = time.time() - start_time
                MetricsTracker.record_request(processing_time, is_error=True)
                raise e
        return wrapper
    return decorator