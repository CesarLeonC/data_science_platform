import sys
import os
import numpy as np
import pandas as pd
import tensorflow as tf

from pyspark.sql import SparkSession

if __name__ == "__main__":
    spark = SparkSession.builder.appName("PruebaPython").getOrCreate()
    print(f"\n\n\nPrueba para identificar la salida de valores de Spark.\n")

    print(f"Pandas version: {pd.__version__}\nNumpy version: {np.version.version}\nTensorflow version: {tf.__version__}\n")

    aleatorio = np.random.default_rng(seed=71)
    numeros_aleatorios = aleatorio.standard_normal(dtype=np.float32)

    print(f"El número aleatorio obtenido es: {numeros_aleatorios}\n")

    spark.stop()
