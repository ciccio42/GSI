import argparse
import glob
import os
from collections import OrderedDict
# import debugpy 

def convert(src_file_path, dest_file_path, undirected=False):

    # open file
    with open(src_file_path) as f:

        # read lines
        lines = f.readlines()

        num_nodes = 0
        # num_edges = 0
        nodes_dict = OrderedDict()
        edges_dict = OrderedDict()
        num_edges = 0
        vertex_label_set = set()
        max_edge_label = 1
        
        for line_indx, line in enumerate(lines):
            if line_indx == 0:
                num_nodes = int(line.split('\n')[0])
                print(f"Number of nodes: {num_nodes}")
            
            elif(line_indx - 1) < num_nodes:
                line_elements = line.split(' ')  
                # add 1 to labels as described in README
                vertex_label = int(line_elements[1].split('\n')[0])+1  
                nodes_dict[int(line_elements[0])] = vertex_label # id, label 
                vertex_label_set.add(vertex_label)
                # if vertex_label > max_vertex_label:
                #     max_vertex_label = vertex_label
            
            line_elements = line.split(' ')
            if ((line_indx - 1) >= num_nodes and (len(line_elements) == 1)):
                num_edges += int(line_elements[0])
                
            elif ((line_indx - 1) >= num_nodes and (len(line_elements) == 2)):
                if edges_dict.get(int(line_elements[0]), None) is None:
                    edges_dict[int(line_elements[0])] = []
                edges_dict[int(line_elements[0])].append(int(line_elements[1].split('\n')[0])) # src, dest

                # DBPL is undirected graph, GSI uses directed edges
                # WebGoogle is directed graph
                if undirected:
                    if edges_dict.get(int(line_elements[1]), None) is None:
                        edges_dict[int(line_elements[1])] = []
                    edges_dict[int(line_elements[1])].append(int(line_elements[0])) # dest, src
                
    # print(edges_dict) 
    # start convertion
    num_distinct_vertex_labels = len(vertex_label_set)
    with open(dest_file_path, 'w') as f:
        
        f.write(f"t # 0\n")
        f.write(f"{num_nodes} {num_edges} {num_distinct_vertex_labels} {max_edge_label}\n")
        
        for node_id, node_label in nodes_dict.items():
            f.write(f"v {node_id} {node_label}\n")
            
        for src in edges_dict.keys():
            # sort destinations in ascending order
            edges_dict[src].sort()
            for dest in edges_dict[src]:
                f.write(f"e {src} {dest} {1}\n")

        f.write("t # -1\n")
    f.close()
        


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--src_folder_path', type=str,
                        default='/dataset/DBLP')
    parser.add_argument('--dest_folder_path', type=str,
                        default='/dataset/DBLP/GSI_format')
    parser.add_argument('--undirected', action='store_true',
                        help='Set this flag if the input graphs are undirected.')
    parser.add_argument('--graph_path', type=str,
                        default='')
    args = parser.parse_args()


    print(f"Loading files from {args.src_folder_path}")
    src_graph_paths = glob.glob(os.path.join(
        args.src_folder_path, args.graph_path, "*.grf"))
    print(src_graph_paths)

    out_folder = os.path.join(os.path.join(
        args.dest_folder_path, args.graph_path))
    if not os.path.isdir(out_folder):
        os.makedirs(out_folder, exist_ok=True)

    for indx, graph_path in enumerate(src_graph_paths):
        # if indx == 0:
        file_name = graph_path.split('/')[-1]
        print(f"Converting file {graph_path} - Undirected: {args.undirected}")
        convert(src_file_path=graph_path,
                dest_file_path=os.path.join(out_folder, file_name),
                undirected=args.undirected)
