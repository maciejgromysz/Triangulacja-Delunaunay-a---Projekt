from Bowyer_Watson_przekatne import triangulation_flipping, find_triangle_walk, find_triangle_naive
import json, time

sets = {}

for set_name in ["circle.json", "clusters.json", "grid.json", "uniform.json"]:

    with open("efficiency_test_sets/" + set_name) as f:
        points = [tuple(p) for p in json.load(f)]
        sets[set_name] = points

def time_runtime(algorithm, finding_method, point_set, uniform_grid=False):
    t1 = time.time()
    algorithm(point_set, finding_method, uniform_grid=uniform_grid)
    t2 = time.time()
    return t2-t1

algorithms = [(triangulation_flipping, "edge flipping")]
finding_methods = [(find_triangle_walk, "edge walk"), (find_triangle_naive, "brute force")]

for algorithm, algo_name in algorithms:
    print("---------------------------")
    print(algo_name)
    for finding_method, find_method_name in finding_methods:
        print(find_method_name)
        for set_name, set in sets.items():
            print("--")
            print(set_name)
            # print(time_runtime(algorithm, finding_method, set))
            _, _, time_dict = algorithm(set, finding_method)
            for etap, timer in time_dict.items():
                print(f"{etap}: {timer}")
            print(f"RAZEM: {sum(time_dict.values())}")

        if find_method_name == "edge walk":
            print("uniform grid walk")
            for set_name, set in sets.items():
                print("--")
                print(set_name)
                # print(time_runtime(algorithm, finding_method, set, uniform_grid=True))
                _, _, time_dict = algorithm(set, finding_method, uniform_grid=True)
                for etap, timer in time_dict.items():
                    print(f"{etap}: {timer}")
                print(f"RAZEM: {sum(time_dict.values())}")
