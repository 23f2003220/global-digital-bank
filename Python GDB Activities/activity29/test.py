from concurrent.futures import ThreadPoolExecutor

executor = ThreadPoolExecutor(max_workers=3)


def balance():
    return 50000

#print(balance())

executor.submit(balance, 1001, 5000)



'''

exceutor = threadpool manager
submit = task, need for execution


we r using deposit not deposit()
bcoz here deposit is callable method for submit
'''
