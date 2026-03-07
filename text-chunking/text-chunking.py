def text_chunking(tokens, chunk_size, overlap):
    """
    Split tokens into fixed-size chunks with optional overlap.
    """
    # Write code here
    lst = []
    start = 0
    end = chunk_size
    while((start+overlap <= len(tokens)-1) or (end <= len(tokens))): 
        lst.append(tokens[start:end])
        start = end-overlap
        end = start + chunk_size
    return lst