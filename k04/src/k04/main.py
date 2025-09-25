import numpy as np

def find_results(c, lst):
    c = np.array(c)
    lst = np.array(lst)

    x = np.arange(256)
    y = np.arange(256)
    z = np.arange(256)
    X, Y, Z = np.meshgrid(x, y, z, indexing='ij')

    points = np.stack([X, Y, Z], axis=-1)

    all_distances = np.sum((points[np.newaxis, ...] - c[:, np.newaxis, np.newaxis, np.newaxis])**2, axis=-1)

    c_distances = lst[:, np.newaxis, np.newaxis, np.newaxis] ** 2

    judge = np.abs(all_distances - c_distances) < 0.001

    found = np.all(judge, axis=0)

    location = np.argwhere(found)

    return location.tolist()

def adjustc(c, lst):
    min_index = np.argmin(lst)
    max_index = np.argmax(lst)
    c = np.array(c)
    c[min_index] += 20
    c[max_index] -= 20
    c = c.tolist()
    return c

def input_distances(c):
    lst = []
    for i in range(len(c)):
        print(f"座標は：{c[i]}, dを入力してください:")
        d = float(input())
        if d == 0:
            print("終了します。")
            return None
        lst.append(d)
    return lst

def input_results(results,c,lst):
    index = 0
    while index < len(results):
        print(f"座標は：{results[index]},dを入力してください:")
        d = float(input())
        if d == 0:
            print("終了します。")
            break
        index += 1
        if index == len(results):
            c = adjustc(c,np.array(lst))
            main(c)

def main(c):
    while True:
        lst = input_distances(c)
        if lst is None:
            break
        result = find_results(c, lst)
        if result:
            input_results(result,c,lst)
            break



c = [[128, 128, 128],
     [128, 178, 128],
     [178, 128, 128]]

main(c)
