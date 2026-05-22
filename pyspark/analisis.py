"""
PySpark - Análisis de Datos Académicos
Procesa inscripciones y genera estadísticas por curso y estudiante
"""
from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, count, max, min, col, round as spark_round
import os

def crear_sesion():
    return SparkSession.builder \
        .appName("AcademicaView - Análisis de Datos") \
        .config("spark.jars", "/opt/spark/jars/mysql-connector-j-8.0.33.jar") \
        .getOrCreate()

def leer_mysql(spark, tabla):
    db_host = os.getenv("DB_HOST", "mysql")
    db_name = os.getenv("DB_NAME", "academicaview")
    db_user = os.getenv("DB_USER", "root")
    db_pass = os.getenv("DB_PASSWORD", "root")

    return spark.read \
        .format("jdbc") \
        .option("url", f"jdbc:mysql://{db_host}:3306/{db_name}") \
        .option("dbtable", tabla) \
        .option("user", db_user) \
        .option("password", db_pass) \
        .option("driver", "com.mysql.cj.jdbc.Driver") \
        .load()

def analisis_notas_por_curso(spark):
    print("\n=== ANÁLISIS DE NOTAS POR CURSO ===")
    inscripciones = leer_mysql(spark, "inscripciones")
    cursos = leer_mysql(spark, "cursos")

    df = inscripciones.join(cursos, inscripciones.curso_id == cursos.id)
    resultado = df.groupBy("nombre").agg(
        spark_round(avg("nota"), 2).alias("promedio"),
        spark_round(max("nota"), 2).alias("nota_maxima"),
        spark_round(min("nota"), 2).alias("nota_minima"),
        count("*").alias("total_estudiantes")
    )
    resultado.show()
    return resultado

def analisis_rendimiento_estudiantes(spark):
    print("\n=== RENDIMIENTO POR ESTUDIANTE ===")
    inscripciones = leer_mysql(spark, "inscripciones")
    estudiantes = leer_mysql(spark, "estudiantes")
    usuarios = leer_mysql(spark, "usuarios")

    df = inscripciones \
        .join(estudiantes, inscripciones.estudiante_id == estudiantes.id) \
        .join(usuarios, estudiantes.usuario_id == usuarios.id)

    resultado = df.groupBy("nombre", "apellido", "codigo").agg(
        spark_round(avg("nota"), 2).alias("promedio_general"),
        count("*").alias("cursos_inscritos")
    ).orderBy(col("promedio_general").desc())
    resultado.show()
    return resultado

def analisis_distribucion_notas(spark):
    print("\n=== DISTRIBUCIÓN DE NOTAS ===")
    inscripciones = leer_mysql(spark, "inscripciones").filter(col("nota").isNotNull())

    # Clasificar notas
    from pyspark.sql.functions import when
    df = inscripciones.withColumn("categoria",
        when(col("nota") >= 4.5, "Excelente")
        .when(col("nota") >= 4.0, "Bueno")
        .when(col("nota") >= 3.0, "Aprobado")
        .otherwise("Reprobado")
    )
    resultado = df.groupBy("categoria").count().orderBy("categoria")
    resultado.show()
    return resultado

def guardar_resultados(df, nombre):
    ruta = f"/tmp/resultados/{nombre}"
    df.coalesce(1).write.mode("overwrite").option("header", "true").csv(ruta)
    print(f"✓ Resultados guardados en {ruta}")

if __name__ == "__main__":
    print("Iniciando análisis PySpark de AcademicaView...")
    spark = crear_sesion()
    spark.sparkContext.setLogLevel("WARN")

    notas_curso = analisis_notas_por_curso(spark)
    rendimiento = analisis_rendimiento_estudiantes(spark)
    distribucion = analisis_distribucion_notas(spark)

    os.makedirs("/tmp/resultados", exist_ok=True)
    guardar_resultados(notas_curso, "notas_por_curso")
    guardar_resultados(rendimiento, "rendimiento_estudiantes")
    guardar_resultados(distribucion, "distribucion_notas")

    print("\n✅ Análisis completado exitosamente.")
    spark.stop()
