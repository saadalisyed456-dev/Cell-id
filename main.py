import time

def recall(cell_id = 0):

  print(f"🧠 Cell {cell_id} - Not here")
  time.sleep(0.002)

  recall(cell_id + 1)

recall()