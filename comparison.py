import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation


def insertion_sort_steps(arr):
    # make a copy of the array and list to store sorting steps
    a = arr[:]
    states = [a[:]]
    # start sorting from second element
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        # shift elements greater than key to the right
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
            states.append(a[:])  # record step
        a[j + 1] = key  # insert key at correct position
        states.append(a[:])  # record step
    return states  # return all recorded steps


def shell_sort_steps(arr):
    # make a copy of the array and list to store sorting steps
    a = arr[:]
    states = [a[:]]
    n = len(a)
    gap = n // 2  # initial gap value
    # loop until gap becomes zero
    while gap > 0:
        # perform insertion-like sorting for each gap
        for i in range(gap, n):
            temp = a[i]
            j = i
            while j >= gap and a[j - gap] > temp:
                a[j] = a[j - gap]
                j -= gap
                states.append(a[:])  # record step
            a[j] = temp
            states.append(a[:])  # record step
        gap //= 2  # reduce gap by half
    return states  # return all recorded steps


def visualize_sorting(insertion_states, shell_states):
    # create figure with two subplots for both algorithms
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6))
    fig.suptitle("Insertion Sort vs Shell Sort Visualization")

    # initial bar plots for both sorts
    bars1 = ax1.bar(
        range(len(insertion_states[0])), insertion_states[0], color="skyblue"
    )
    bars2 = ax2.bar(range(len(shell_states[0])), shell_states[0], color="salmon")

    ax1.set_title("Insertion Sort")
    ax2.set_title("Shell Sort")

    # update function for animation frames
    def update(frame):
        frame_i = min(frame, len(insertion_states) - 1)
        frame_s = min(frame, len(shell_states) - 1)

        # update heights of bars for insertion sort
        for bar, height in zip(bars1, insertion_states[frame_i]):
            bar.set_height(height)
        # update heights of bars for shell sort
        for bar, height in zip(bars2, shell_states[frame_s]):
            bar.set_height(height)
        return bars1 + bars2

    # total number of frames for the animation
    frames = max(len(insertion_states), len(shell_states))
    # create animation
    ani = animation.FuncAnimation(
        fig, update, frames=frames, interval=100, blit=True, repeat=False
    )
    plt.tight_layout()
    plt.show()  # display visualization


if __name__ == "__main__":
    size = 30  # number of elements
    data = random.sample(range(1, size * 5), size)  # generate random list

    # get sorting steps for both algorithms
    insertion_states = insertion_sort_steps(data)
    shell_states = shell_sort_steps(data)

    # visualize both sorting processes
    visualize_sorting(insertion_states, shell_states)
