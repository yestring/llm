FROM nvcr.io/nvidia/vllm:latest

COPY ./merged_model /model

EXPOSE 8000

CMD ["python3", "-m", "vllm.entrypoints.openai.api_server", \
     "--model", "/model", \
     "--trust-remote-code", \
     "--tensor-parallel-size", "1", \
     "--gpu-memory-utilization", "0.9", \
     "--port", "8000"]