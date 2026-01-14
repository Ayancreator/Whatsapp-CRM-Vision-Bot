import subprocess
import time
import requests
import ollama

def is_ollama_running():
    # Start Ollama in background
    subprocess.Popen(["ollama", "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("Initilizing...")
    # Wait until Ollama server is up
    def wait_for_ollama(timeout=30):
        start_time = time.time()
        while time.time() - start_time < timeout:
            try:
                r = requests.get("http://localhost:11434")
                if r.status_code == 200:
                    print("Ollama server is ready!")
                    return True
            except requests.exceptions.ConnectionError:
                pass
            time.sleep(1)
        return False

    if not wait_for_ollama():
        raise RuntimeError("Ollama server did not start within timeout.")

    # Pull model (if needed)
    ollama.pull("llama3.2:1b")
# is_ollama_running()
# # Chat with the model
# result = ollama.chat(
#     model="llama3.2:1b",
#     messages=[{"role": "user", "content": "Hello from Python!"}],
#     options={"num_predict": 20}
# )
# print(result)
