import pandas as pd
import numpy as np

np.random.seed(42)

timestamps=pd.date_range(start="2024-01-01",periods=500,freq="5min")
cpu=np.clip(np.random.normal(50,20,500),5,95)
memory=np.clip(np.random.normal(55,18,500),10,95)
network=np.clip(np.random.normal(200,80,500),20,500)

df=pd.DataFrame({
    "timestamp":timestamps,
    "cpu_usage":cpu,
    "memory_usage":memory,
    "network_traffic":network
})

df.to_csv("server_metrics.csv",index=False)

print("dataset generated successfully!")