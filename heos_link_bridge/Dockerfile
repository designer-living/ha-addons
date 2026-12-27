ARG BUILD_FROM
FROM $BUILD_FROM

ENV PYTHONUNBUFFERED 1

WORKDIR /app

# Copy data for add-on
COPY run.sh /
COPY requirements.txt requirements.txt
COPY heos_bridge.py heos_bridge.py

RUN pip install -r requirements.txt

RUN chmod a+x /run.sh

# This is here in case we need to switch back to see options.json
# Also change run.sh
# WORKDIR /data
CMD [ "/run.sh" ]
