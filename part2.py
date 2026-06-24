#%%
# -*- coding: utf-8 -*-
import random
import numpy as np
import matplotlib.pyplot as plt
import time

def generate_rnd_array1(n, vmax=1000):
    x = np.zeros(n)
    for i in range(n):
        x[i] = random.randint(0, vmax)*0.01*i
    return x

def generate_rnd_array2(n, vmax=1000):
    x = np.zeros(n)
    for i in range(n):
        x[i] = i + 10*np.sin(2*np.pi*0.01)*random.randint(0, vmax)
    return x


def quicksort(arr2sort):
    # Base case:
    if arr2sort.shape[0]<=1:
        return arr2sort
    # Recursive case
    else:
        i = 0 # represents the size of the first partition  
        j = 0
        
        # Choosing a pivot:
        # in this implementation, the pivot is chosen 
        # as the last element
        pivot = arr2sort[-1] # the pivot
        
        # Looping over every element of the array
        # and creating a first partition of elements lower
        # than the pivot, and a second with elements greater 
        # than the pivot.
        for j in range(0,arr2sort.shape[0]):
            # check if the j element belongs to the first partition
            if arr2sort[j] <= pivot:
                # swap the element in j to the current partition
                # boundary (tracked by index i)
                temp = arr2sort[j]
                arr2sort[j] = arr2sort[i]
                arr2sort[i] = temp
                
                # increase the i, since the first partition 
                # has now one extra element
                i += 1
        
        # the element in arr2sort[i-1] is necessarily the pivot, 
        # and is guaranteed to be in the correct position
        # since it divides the two partitions!
        # we can then remove the pivot and repeat the process 
        # recursively!

        first = arr2sort[:i-1] # First partition (without pivot)
        second = arr2sort[i:] # Second partition (without pivot)
        
        # Repeat the process recursevely
        first_sorted = quicksort(first)
        second_sorted = quicksort(second)
        
        # Joining the resulting sorted partitions and pivot 
        return np.concatenate((first_sorted,np.array([arr2sort[i-1]]),second_sorted))

def mergesort(list2sort):
    # Base case
    if len(list2sort)<=1:
        return list2sort
    
    #Recursive case:
    else:
        # Dividing the list in two halves
        middle = len(list2sort)//2
        first = list2sort[:middle]
        second = list2sort[middle:]
        
        # Sort each half independently
        first_sorted = mergesort(first)
        second_sorted = mergesort(second)
        
        # Combining the two sorted lists into a new sorted list
        combined = []
        i = 0
        j = 0
        while i<len(first) and j<len(second):
            if first_sorted[i]<second_sorted[j]:
                combined.append(first_sorted[i])
                i+=1
            else:
                combined.append(second_sorted[j])
                j+=1
        
        # One of the partitions is empty.
        # Extending the last elements of the remaining list
        combined.extend(first_sorted[i:]) # maybe an empty list
        combined.extend(second_sorted[j:]) # maybe an empty list
        
        return combined        

def bubblesort(arr2sort):
    # Loop over the array
    for i in range(1,arr2sort.shape[0]):
        for j in range(arr2sort.shape[0]-i):
            # Sort neighboring elements
            if arr2sort[j]>arr2sort[j+1]:
                temp = arr2sort[j]
                arr2sort[j] = arr2sort[j+1]
                arr2sort[j+1] = temp
        # At the end of this loop, the maximum element is
        # at the end of the array. This means that the next 
        # time we do the same process we don't need to include 
        # that element. That's why j only goes until one less
        # element every time (shape-i)
    return arr2sort

def average_time(data: np.array, n: int, f) -> float or None:
    """
        Measures the average time to sort the given array data over the number of
        repeated trials n using the sorting function f.

    Parameters
    ----------
    data : np.array
        The array that will be sorted.
    n : int
        The number of repetitions.
    f : function
        The sorting function.

    Returns
    -------
    float or None
        The average time taken to sort the array, or None if n <= 10.
    """
    total_time = 0.0
    if n > 10: # condition to have an accurate estimate
        for repeat in range(n):
            data_copy = data.copy()
            time_start = time.perf_counter()
            f(data_copy)
            time_stop = time.perf_counter()
            time_diff = time_stop - time_start # time taken for one sorting trial
            total_time += time_diff
        time_average = total_time / n
        return time_average
    else:
        print("The number of repetitions is not enough to give an accurate estimate.")
        return None

def estimate_complexity(data: np.array, n_samples: np.array(int), f):
    """
        Computes the average time taken to sort the first n elements of the array
        data using the sorting function f.

    Parameters
    ----------
    data : np.array
        The array that will be sorted.
    n_samples : np.array(int)
        An array containing the different test sizes.
    f : function
        The sorting function.
    
    Returns
    -------
    np.array
        An array containing the average times for sorting the first n elements of
        the array data.
    """
    avg_time_arr = np.zeros(len(n_samples), dtype=float) # array of size of number of samples
    for i,n in enumerate(n_samples):
        trial_time = average_time(data[:n],15,f)
        avg_time_arr[i] = trial_time
    return avg_time_arr


def main():
    arr1 = generate_rnd_array1(1000)
    arr2 = generate_rnd_array2(1000)
    test_sizes = np.array([10,50,100,200,300,400,500,600,700,800,900,1000])

    #https://matplotlib.org/cheatsheets/_images/cheatsheets-1.png help for the project
    #https://matplotlib.org/stable/ also helpful
    #https://www.geeksforgeeks.org/python/how-to-set-the-spacing-between-subplots-in-matplotlib-in-python/ for the space between subplots

    x = np.arange(1000)
    fig, ax = plt.subplots(3,1)

    fig.tight_layout(pad=2.75)

    
    ax[0].plot(x,arr1,"b-",label="Random Array 1",alpha=0.8) #using alpha to make the red more visible
    ax[0].plot(x,arr2,"r-",label="Random Array 2")
    ax[0].set_title("Random Arrays")
    ax[0].legend()
    ax[0].set_xlabel("Index")
    ax[0].set_ylabel("Value")
    ax[0].grid()

    #sorting
    arr1_bubblesort = bubblesort(arr1.copy())
    arr2_mergesort = mergesort(arr2.copy())

    ax[1].plot(x,arr1_bubblesort,"b-",label="Random Array 1 Bubblesort",alpha=0.8) #using alpha to make the red more visible
    ax[1].plot(x,arr2_mergesort,"r-",label="Random Array 2 Mergesort")
    ax[1].set_title("Random Arrays sorted")
    ax[1].legend()
    ax[1].set_xlabel("Index")
    ax[1].set_ylabel("Value")
    ax[1].grid()
    
    #complexity estimation
    arr1_bubblesort_times = estimate_complexity(arr1,test_sizes,bubblesort)
    arr2_bubblesort_times = estimate_complexity(arr2,test_sizes,bubblesort)
    arr1_mergesort_times = estimate_complexity(arr1,test_sizes,mergesort)
    arr2_mergesort_times = estimate_complexity(arr2,test_sizes,mergesort)

    ax[2].plot(test_sizes,arr1_bubblesort_times,"b-",label="Bubblesort on Array 1",alpha=0.8) #using alpha to make the red more visible
    ax[2].plot(test_sizes,arr2_bubblesort_times, color="#000080", linestyle="-", label="Bubblesort on Array 2")
    ax[2].plot(test_sizes,arr1_mergesort_times,color="#B22222",linestyle="-",label="Mergesort on Array 1")
    ax[2].plot(test_sizes,arr2_mergesort_times,"r-",label="Mergesort on Array 2")
    ax[2].set_title("Sorting Time Complexity")
    ax[2].legend()
    ax[2].set_xlabel("Number of samples considered")
    ax[2].set_ylabel("Average Time to sort (s)")
    ax[2].grid()
    
    plt.show()
    
    return None


if __name__=="__main__":
    main()
# %%
