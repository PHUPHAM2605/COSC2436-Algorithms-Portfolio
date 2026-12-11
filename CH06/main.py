from collections import deque

# Social/professional network (adjacency list). Note the deliberate cycle: peggy -> you
network = {
    "you": ["alice", "bob", "claire"],
    "bob": ["anuj", "peggy"],
    "alice": ["peggy"],
    "claire": ["thom", "jonny"],
    "jonny": ["sam"],
    "anuj": [],
    "peggy": ["you"],
    "thom": [],
    "sam": [],
}

# What each person knows how to do
skills = {
    "alice": ["design"],
    "bob": ["sales"],
    "claire": ["marketing"],
    "anuj": ["manufacturing"],
    "peggy": ["accounting"],
    "thom": ["writing"],
    "jonny": ["photography"],
    "sam": ["python"],
}


def person_has_skill(name, skill_to_find):
    """Return True if `name` has `skill_to_find`; unknown names have no skills."""
    persons_skills = skills.get(name, [])
    return skill_to_find in persons_skills


def search(start_name, skill_to_find):
    """BFS: does anyone reachable from start_name have the skill?"""
    search_queue = deque()
    search_queue.extend(network.get(start_name, []))
    searched = set()

    while search_queue:
        person = search_queue.popleft()
        if person not in searched:
            if person_has_skill(person, skill_to_find):
                return True
            else:
                search_queue.extend(network.get(person, []))
                searched.add(person)

    return False


def search_shortest_path(start_name, skill_to_find):
    """BFS with distance: hops to the nearest person with the skill, or -1."""
    search_queue = deque([(neighbor, 1) for neighbor in network.get(start_name, [])])
    searched = set()

    while search_queue:
        person, distance = search_queue.popleft()
        if person not in searched:
            if person_has_skill(person, skill_to_find):
                return distance
            else:
                for neighbor in network.get(person, []):
                    search_queue.append((neighbor, distance + 1))
                searched.add(person)

    return -1


def search_with_path(start_name, skill_to_find):
    """BFS with predecessors: shortest path [start, ..., match], or [] if none."""
    search_queue = deque(network.get(start_name, []))
    searched = set()
    came_from = {neighbor: start_name for neighbor in network.get(start_name, [])}

    while search_queue:
        person = search_queue.popleft()
        if person not in searched:
            if person_has_skill(person, skill_to_find):
                # walk backwards through came_from to build the path
                path = [person]
                while path[-1] != start_name:
                    path.append(came_from[path[-1]])
                path.reverse()
                return path
            else:
                for neighbor in network.get(person, []):
                    if neighbor not in came_from:  # only the FIRST discovery counts
                        came_from[neighbor] = person
                        search_queue.append(neighbor)
                searched.add(person)

    return []


if __name__ == "__main__":
    print("Does anyone in my network know Python?",
          search("you", "python"))                     # Expect: True

    print("Does anyone know astronomy?",
          search("you", "astronomy"))                  # Expect: False

    print("Hops to nearest manufacturing contact:",
          search_shortest_path("you", "manufacturing")) # Expect: 2

    print("Hops to nearest python contact:",
          search_shortest_path("you", "python"))        # Expect: 3

    print("Hops to nonexistent skill:",
          search_shortest_path("you", "astronomy"))     # Expect: -1

    print("Path to manufacturing contact:",
          search_with_path("you", "manufacturing"))     # Expect: ['you', 'bob', 'anuj']