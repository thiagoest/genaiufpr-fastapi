FROM continuumio/miniconda3
WORKDIR /app
COPY environment.yml .
RUN conda env create -f environment.yml
COPY app.py .
CMD ["conda", "run", "--no-capture-output", "-n", "vec_api", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]