# Utilise une image avec bureau léger + VNC/noVNC
FROM accetto/ubuntu-vnc-xfce:22.04

USER root
# Libs nécessaires à Kivy/opencv
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-pip \
    libgl1 libgles2 libegl1 \
    libsdl2-2.0-0 libsdl2-image-2.0-0 libsdl2-mixer-2.0-0 libsdl2-ttf-2.0-0 \
    libmtdev1 libportmidi0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Dépendances Python
COPY requirements.txt .
RUN pip3 install --upgrade pip && pip3 install -r requirements.txt

# Code
COPY . /app

# Démarre l'app après le lancement du bureau/noVNC
ENV STARTUP="python3 /app/main.py" \
    KIVY_NO_CONSOLELOG=1 \
    API_URL=http://api:8000/predict

# noVNC:6901  (ouvre dans le navigateur) / VNC:5901 (optionnel)
EXPOSE 6901 5901

# Pas de CMD: l'image de base démarre VNC/noVNC et exécute $STARTUP
