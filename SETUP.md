# DnD Pipeline SETUP: Solution by Ricardo Santiago Araujo

### 1. Clone the Repository

```bash
git clone https://github.com/RicardoSantiagoAraujo/DnD-pipeline.git
cd DnD-pipeline
```

## SETUP WITH DOCKER

### 2A. Build the Docker Image

```bash
docker build -t dnd-pipeline .
```

---

### 3B. Run the Pipeline

```bash
docker run --rm  -v $(pwd):/app  dnd_pipeline
```

---


## ALTERNATIVELY, SETUP WITH VENV

### 2B. Create a venv

### 3B. Install libraries from requirements.txt file

```bash
pip install -r requirements.txt
```

### 4B. Create a venv

```bash
python -m  dnd_pipeline
```


