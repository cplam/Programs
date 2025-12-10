import numpy as np

def hierarchical_clustering_single_link(distance_matrix, cluster_indexs):
    num_clusters = distance_matrix.shape[0]
    distance_matrix[distance_matrix == 0] = np.max(distance_matrix) + 1 # set diagonal to large value
    min_distance = np.min(distance_matrix)
    min_index = np.argmin(distance_matrix)
    distance_matrix[distance_matrix == np.max(distance_matrix)] = 0

    print("We will merge the two clusters:", cluster_indexs[min_index // num_clusters]," and ",
          cluster_indexs[min_index % num_clusters])
    print("With distance:", min_distance)
    print([cluster_indexs[min_index // num_clusters],
                                                 cluster_indexs[min_index % num_clusters]])
    cluster_indexs[min_index // num_clusters] = cluster_indexs[min_index % num_clusters] = \
     [cluster_indexs[min_index // num_clusters], cluster_indexs[min_index % num_clusters]]
    cluster_indexs.pop(min_index % num_clusters)
    print("Updated cluster indices:", cluster_indexs)

    distance_matrix[min_index // num_clusters: min_index % num_clusters + 1, :] = np.min(
        distance_matrix[min_index // num_clusters: min_index % num_clusters + 1, :],
        axis=0)
    distance_matrix = np.delete(distance_matrix, min_index % num_clusters, axis=0)

    distance_matrix[:, min_index // num_clusters: min_index % num_clusters + 1] = np.min(
        distance_matrix[:, min_index // num_clusters: min_index % num_clusters + 1],
        axis=1).reshape(-1,1)
    
    distance_matrix = np.delete(distance_matrix, min_index % num_clusters, axis=1)
    print("Updated distance matrix:\n", distance_matrix, end="\n\n")

    return distance_matrix, cluster_indexs

def hierarchical_clustering_complete_link(distance_matrix, cluster_indexs):
    num_clusters = distance_matrix.shape[0]
    distance_matrix[distance_matrix == 0] = np.max(distance_matrix) + 1 # set diagonal to large value
    min_distance = np.min(distance_matrix)
    min_index = np.argmin(distance_matrix)
    distance_matrix[distance_matrix == np.max(distance_matrix)] = 0

    print("We will merge the two clusters:", cluster_indexs[min_index // num_clusters]," and ",
          cluster_indexs[min_index % num_clusters])
    print("With distance:", min_distance)
    print([cluster_indexs[min_index // num_clusters],
                                                 cluster_indexs[min_index % num_clusters]])
    cluster_indexs[min_index // num_clusters] = cluster_indexs[min_index % num_clusters] = \
     [cluster_indexs[min_index // num_clusters], cluster_indexs[min_index % num_clusters]]
    cluster_indexs.pop(min_index % num_clusters)
    print("Updated cluster indices:", cluster_indexs)

    distance_matrix[min_index // num_clusters: min_index % num_clusters + 1, :] = np.max(
        distance_matrix[min_index // num_clusters: min_index % num_clusters + 1, :],
        axis=0)
    distance_matrix = np.delete(distance_matrix, min_index % num_clusters, axis=0)

    distance_matrix[:, min_index // num_clusters: min_index % num_clusters + 1] = np.max(
        distance_matrix[:, min_index // num_clusters: min_index % num_clusters + 1],
        axis=1).reshape(-1,1)
    
    distance_matrix = np.delete(distance_matrix, min_index % num_clusters, axis=1)

    # This is very important to reset the diagonal to 0
    diagonal_indices = np.arange(distance_matrix.shape[0]) == np.arange(distance_matrix.shape[0])[:, np.newaxis]
    distance_matrix[diagonal_indices] = 0

    print("Updated distance matrix:\n", distance_matrix, end="\n\n")

    return distance_matrix, cluster_indexs


def main():
    S = np.array([2,4,5,20,25,39,43,44])
    cluster_indexs = (np.arange(len(S)) + 1).tolist()
    S = np.sort(S) # sort the dataset S
    distance_matrix = np.abs(S - S[:,np.newaxis])
    print("The pairwise distance is calculated as following: \n", distance_matrix)
    
    metric = input("Which part you would like to calculate? ")
    # Input 'a' is single linkage for Part A
    # Input 'b' is complete linkage for Part B


    # Hierarchical Clustering - Single Linkage
    matrix = distance_matrix
    for _ in range(distance_matrix.shape[0] - 1):
        if metric == 'a':
            matrix, cluster_indexs = hierarchical_clustering_single_link(matrix, cluster_indexs)
        else:
            matrix, cluster_indexs = hierarchical_clustering_complete_link(matrix, cluster_indexs)


if __name__ == "__main__":
    main()