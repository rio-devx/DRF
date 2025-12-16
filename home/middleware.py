"""
Custom Middleware Examples for Django + DRF
"""
import time
from django.utils.deprecation import MiddlewareMixin
from rest_framework.response import Response
from rest_framework import status


class RequestLoggingMiddleware(MiddlewareMixin):
    """
    Middleware to log all incoming requests
    """
    def process_request(self, request):
        """Called before the view is executed"""
        print(f"\n{'='*50}")
        print(f"📥 Incoming Request")
        print(f"Method: {request.method}")
        print(f"Path: {request.path}")
        print(f"User: {request.user}")
        print(f"IP: {self.get_client_ip(request)}")
        print(f"{'='*50}\n")
        
        # Store start time for response timing
        request.start_time = time.time()
        
        # Return None to continue processing
        return None
    
    def process_response(self, request, response):
        """Called after the view is executed"""
        # Calculate request processing time
        if hasattr(request, 'start_time'):
            duration = time.time() - request.start_time
            print(f"\n{'='*50}")
            print(f"📤 Outgoing Response")
            print(f"Status Code: {response.status_code}")
            print(f"Processing Time: {duration:.3f} seconds")
            print(f"{'='*50}\n")
        
        return response
    
    @staticmethod
    def get_client_ip(request):
        """Get the client's IP address"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip


class CustomHeaderMiddleware(MiddlewareMixin):
    """
    Middleware to add custom headers to all responses
    """
    def process_response(self, request, response):
        # Add custom headers
        response['X-Custom-Header'] = 'Django-DRF-API'
        response['X-Powered-By'] = 'Rohit'
        response['X-Request-ID'] = str(time.time())
        
        return response


class AuthenticationCheckMiddleware(MiddlewareMixin):
    """
    Middleware to check authentication for specific paths
    """
    # Paths that don't require authentication
    EXEMPT_PATHS = [
        '/api/auth/login/',
        '/api/auth/register/',
        '/admin/',
        '/swagger/',
        '/redoc/',
    ]
    
    def process_request(self, request):
        # Skip authentication check for exempt paths
        for path in self.EXEMPT_PATHS:
            if request.path.startswith(path):
                return None
        
        # Example: Add custom authentication logic here
        # if not request.user.is_authenticated:
        #     return JsonResponse(
        #         {'error': 'Authentication required'}, 
        #         status=401
        #     )
        
        return None


class ExceptionHandlingMiddleware(MiddlewareMixin):
    """
    Middleware to handle exceptions globally
    """
    def process_exception(self, request, exception):
        """Called when a view raises an exception"""
        print(f"\n❌ Exception Occurred: {str(exception)}")
        print(f"Request Path: {request.path}")
        print(f"Exception Type: {type(exception).__name__}\n")
        
        # You can return a custom response here
        # return JsonResponse({
        #     'error': 'Internal Server Error',
        #     'message': str(exception)
        # }, status=500)
        
        # Return None to let Django handle it normally
        return None


class RequestTimingMiddleware:
    """
    Modern Django middleware (callable class style)
    Measures request processing time
    """
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Code executed before the view
        start_time = time.time()
        
        # Call the next middleware or view
        response = self.get_response(request)
        
        # Code executed after the view
        duration = time.time() - start_time
        
        # Add timing header to response
        response['X-Request-Duration'] = f"{duration:.3f}s"
        
        return response


class APIVersionMiddleware:
    """
    Middleware to handle API versioning
    """
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Check for API version in headers
        api_version = request.META.get('HTTP_X_API_VERSION', 'v1')
        
        # Store version in request for use in views
        request.api_version = api_version
        
        # Process request
        response = self.get_response(request)
        
        # Add version info to response
        response['X-API-Version'] = api_version
        
        return response


class CORSCustomMiddleware:
    """
    Custom CORS middleware (example - use django-cors-headers in production)
    """
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        response = self.get_response(request)
        
        # Add CORS headers
        response['Access-Control-Allow-Origin'] = '*'
        response['Access-Control-Allow-Methods'] = 'GET, POST, PUT, PATCH, DELETE, OPTIONS'
        response['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
        
        return response


class APIKeyAuthMiddleware:
    """
    Practical Example: API Key Authentication Middleware
    Checks for API key in request headers
    """
    # Valid API keys (in production, store in database or environment variables)
    VALID_API_KEYS = [
        'sk_test_12345',
        'sk_live_67890',
        'your-secret-api-key'
    ]
    
    # Paths that don't require API key
    EXEMPT_PATHS = [
        '/admin/',
        '/api/auth/login/',
        '/api/auth/register/',
        '/swagger/',
        '/redoc/',
    ]
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Skip API key check for exempt paths
        if self.is_exempt(request.path):
            return self.get_response(request)
        
        # Get API key from header
        api_key = request.META.get('HTTP_X_API_KEY', '')
        
        # Validate API key
        if not api_key:
            return self.unauthorized_response('API key is required. Send it in X-API-Key header.')
        
        if api_key not in self.VALID_API_KEYS:
            return self.unauthorized_response('Invalid API key.')
        
        # API key is valid - continue processing
        # Optionally, attach API key info to request
        request.api_key = api_key
        
        return self.get_response(request)
    
    def is_exempt(self, path):
        """Check if path is exempt from API key authentication"""
        return any(path.startswith(exempt) for exempt in self.EXEMPT_PATHS)
    
    @staticmethod
    def unauthorized_response(message):
        """Return 401 Unauthorized response"""
        from django.http import JsonResponse
        return JsonResponse(
            {
                'error': 'Unauthorized',
                'message': message
            },
            status=401
        )

