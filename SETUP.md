# DnD Pipeline SETUP: Solution by Ricardo Santiago Araujo

### 1. Clone the Repository

```bash
git clone https://github.com/RicardoSantiagoAraujo/DnD-pipeline.git
cd DnD-pipeline
```

## SETUP WITH DOCKER

### 2A. Build the Docker Image

```bash
docker build -t dnd_pipeline .
```

---

### 3B. Run the Pipeline with optional arguments

To get help on how to use the pipeline:
```bash
docker run --rm  -v $(pwd):/app  dnd_pipeline -h
```

To obtain a specific list of monsters based on a list of names:
```bash
docker run --rm  -v $(pwd):/app  dnd_pipeline [-m] [monster1 monster2 monster3]
docker run --rm  -v $(pwd):/app  dnd_pipeline -m "Goblin" "Skeleton" "Barbed Devil" "Dretch" "Warhorse"
```

To obtain a random list of N monsters:
```bash
docker run --rm  -v $(pwd):/app  dnd_pipeline [-r] [N]
docker run --rm  -v $(pwd):/app  dnd_pipeline -r 5
```

---


## ALTERNATIVELY, SETUP WITH VENV

### 2B. Create a venv

### 3B. Install libraries from requirements.txt file

```bash
pip install -r requirements.txt
```

### 4B. Run the Pipeline with optional arguments

To get help on how to use the pipeline:
```bash
python -m dnd_pipeline -h
```

To obtain a specific list of monsters based on a list of names:
```bash
python -m dnd_pipeline [-m] [monster1 monster2 monster3]
python -m dnd_pipeline -m "Goblin" "Skeleton" "Barbed Devil" "Dretch" "Warhorse"
```

To obtain a random list of N monsters:
```bash
python -m dnd_pipeline [-r] [N]
python -m dnd_pipeline -r 5
```
