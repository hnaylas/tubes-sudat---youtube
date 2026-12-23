def add_vertex(graph, video):
    if video.id not in graph:
        graph[video.id] = []

# menghubungkan 2 video yg punya kategori sama
def add_edge(graph, video1, video2):
    if video2 not in graph[video1.id]:
        graph[video1.id].append(video2)

    if video1 not in graph[video2.id]:
        graph[video2.id].append(video1)

# menghapus hubungan antara 2 video
def remove_edge(graph, video_id1, video_id2):
    if video_id1 not in graph or video_id2 not in graph:
        return False

    for video in graph[video_id1]:
        if video.id == video_id2:
            graph[video_id1].remove(video)
            break

    for video in graph[video_id2]:
        if video.id == video_id1:
            graph[video_id2].remove(video)
            break

    return True

# buat graph dr seluruh data, video dg kategori sama akan saling terhubung
def build_graph(videos):
    graph = {}

    # menambahkan semua video sebagai vertex
    for video in videos:
        add_vertex(graph, video)

    # menghubungkan video yang kategorinya sama
    for i in range(len(videos)):
        for j in range(i + 1, len(videos)):
            if videos[i].category == videos[j].category:
                add_edge(graph, videos[i], videos[j])
    return graph


def get_recommendations(graph, video_id):
    if video_id not in graph:
        return []

    return graph[video_id]



def display_graph(graph):
    print("\n===== HUBUNGAN GRAPH VIDEO =====")
    for video_id in graph:
        print("\n" + video_id)
        if len(graph[video_id]) == 0:
            print("  Tidak memiliki hubungan")
        else:
            for video in graph[video_id]:
                print("  +--", video.id, "-", video.title)
