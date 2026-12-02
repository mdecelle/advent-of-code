from time import time

def timer(func):
  def wrapper(*args, **kwargs):
    start = time()
    print(func(*args, **kwargs))
    end = time()
    print("Duration: " + str(end - start))
  return wrapper