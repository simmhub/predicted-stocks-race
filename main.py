import shutil, os
os.makedirs('/output', exist_ok=True)
shutil.copy('/bot/PREDICTED.json','/output/PREDICTED.json')
