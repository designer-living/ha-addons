ARG BUILD_FROM
FROM $BUILD_FROM

ENV PYTHONPATH "${PYTHONPATH}:/app/heos_link_control_proxy"
ENV PYTHONUNBUFFERED 1

WORKDIR /app

# Copy data for add-on
COPY run.sh /
COPY requirements.txt requirements.txt
COPY heos_bridge.py heos_bridge.py
COPY heos_link_control_proxy /app/heos_link_control_proxy/

RUN pip install -r requirements.txt

RUN chmod a+x /run.sh

# This is here in case we need to switch back to see options.json
# Also change run.sh
# WORKDIR /data
CMD [ "/run.sh" ]
