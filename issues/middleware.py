import time

class ResponseTimeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.perf_counter()

        response = self.get_response(request)

        end_time = time.perf_counter()
        response_time = (end_time - start_time) * 1000

        print(
            f"\nMethod: [{request.method}] | Path: {request.path} "
            f"| Status: {response.status_code} "
            f"| Response Time: {response_time:.2f} ms \n"
        )

        return response