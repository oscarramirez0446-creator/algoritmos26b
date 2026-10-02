import time
import random
import ordenamientos

def ejecutar_mediciones():
    sizes = [100, 500, 1000, 2000]
    
    selection_times = []
    bubble_times = []
    insert_times = []
    gnome_times = []
    exchange_times = []
    stooge_times = []

    for size in sizes:
        test_arr = [random.randint(0, 10000) for _ in range(size)]
        
        arr1 = test_arr.copy()
        arr2 = test_arr.copy()
        arr3 = test_arr.copy()
        arr4 = test_arr.copy()
        arr5 = test_arr.copy()
        arr6 = test_arr.copy()
        
        start_sel = time.time()
        ordenamientos.selection_sort(arr1)
        end_sel = time.time()
        selection_times.append(end_sel - start_sel)
        
        start_bub = time.time()
        ordenamientos.bubble_sort_brute_force(arr2)
        end_bub = time.time()
        bubble_times.append(end_bub - start_bub)

        start_insert = time.time()
        ordenamientos.insertion_sort(arr3)
        end_insert = time.time()
        insert_times.append(end_insert - start_insert)

        start_gnome = time.time()
        ordenamientos.gnome_sort(arr4)
        end_gnome = time.time()
        gnome_times.append(end_gnome - start_gnome)

        start_exchange = time.time()
        ordenamientos.exchange_sort(arr5)
        end_exchange = time.time()
        exchange_times.append(end_exchange - start_exchange)

        start_stooge = time.time()
        ordenamientos.stooge_sort(arr6)
        end_stooge = time.time()
        stooge_times.append(end_stooge - start_stooge)
        
        print(f"Completado tamaño: {size}")

    return sizes, selection_times, bubble_times, insert_times, gnome_times, exchange_times, stooge_times