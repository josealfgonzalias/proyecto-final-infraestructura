FROM bitnami/spark:3.5

USER root

# Descargar conector MySQL para Spark
RUN mkdir -p /opt/spark/jars && \
    curl -L https://repo1.maven.org/maven2/com/mysql/mysql-connector-j/8.0.33/mysql-connector-j-8.0.33.jar \
    -o /opt/spark/jars/mysql-connector-j-8.0.33.jar

WORKDIR /app
COPY analisis.py .

CMD ["spark-submit", \
     "--jars", "/opt/spark/jars/mysql-connector-j-8.0.33.jar", \
     "/app/analisis.py"]
