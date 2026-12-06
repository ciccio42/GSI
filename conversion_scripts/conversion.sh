DATASET_NAME="web_Google"
python3 from_vf_to_gsi.py \
    --src_folder_path="/dataset/${DATASET_NAME}" \
    --graph_path="" \
    --dest_folder_path="/dataset/${DATASET_NAME}/GSI_format" \
    # --undirected

for QUERY_SIZE in "64" "32" "16" "8"; do 

    python3 from_vf_to_gsi.py \
        --src_folder_path="/dataset/${DATASET_NAME}" \
        --graph_path="${QUERY_SIZE}/node_induced/original_labels" \
        --dest_folder_path="/dataset/${DATASET_NAME}/GSI_format" \
        # --undirected

    python3 from_vf_to_gsi.py \
        --src_folder_path="/dataset/${DATASET_NAME}" \
        --graph_path="${QUERY_SIZE}/node_induced/label_64" \
        --dest_folder_path="/dataset/${DATASET_NAME}/GSI_format" \
        # --undirected

    python3 from_vf_to_gsi.py \
        --src_folder_path="/dataset/${DATASET_NAME}" \
        --graph_path="${QUERY_SIZE}/node_induced/label_32" \
        --dest_folder_path="/dataset/${DATASET_NAME}/GSI_format" \
        # --undirected

    python3 from_vf_to_gsi.py \
        --src_folder_path="/dataset/${DATASET_NAME}" \
        --graph_path="${QUERY_SIZE}/node_induced/label_16" \
        --dest_folder_path="/dataset/${DATASET_NAME}/GSI_format" \
        # --undirected

    python3 from_vf_to_gsi.py \
        --src_folder_path="/dataset/${DATASET_NAME}" \
        --graph_path="${QUERY_SIZE}/node_induced/label_8" \
        --dest_folder_path="/dataset/${DATASET_NAME}/GSI_format" \
        # --undirected

    python3 from_vf_to_gsi.py \
        --src_folder_path="/dataset/${DATASET_NAME}" \
        --graph_path="${QUERY_SIZE}/node_induced/label_4" \
        --dest_folder_path="/dataset/${DATASET_NAME}/GSI_format" \
        # --undirected

    python3 from_vf_to_gsi.py \
        --src_folder_path="/dataset/${DATASET_NAME}" \
        --graph_path="${QUERY_SIZE}/node_induced/label_2" \
        --dest_folder_path="/dataset/${DATASET_NAME}/GSI_format" \
        # --undirected
done
