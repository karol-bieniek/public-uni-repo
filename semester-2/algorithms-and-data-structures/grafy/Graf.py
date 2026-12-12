import heapq

class Graf:
    def __init__(self, graf_name: str):
        self.board = []
        with open(f"graf_files/{graf_name}", 'r') as file:
            for line in file:
                line = line.rstrip()
                self.board.append(list(line))

        self.start, self.goal = self.find_start_goal()
        self.height = len(self.board)
        self.width = len(self.board[0])
        self.previous, self.path_cost = self.dijksta()


    def calculate_distance(self, neighbor: tuple, current: tuple) -> int:
        nx, ny = neighbor
        cx, cy = current

        if self.board[nx][ny].upper() == 'J' or self.board[cx][cy].upper() == 'J':
            return 0
        elif self.board[nx][ny].upper() == 'X':
            return 0
        else:
            return int(self.board[nx][ny])


    def find_start_goal(self) -> list:
        start_goal = []
        for x, row in enumerate(self.board):
            for y, column in enumerate(row):
                if column.upper() == 'X':
                    start_goal.append((x, y))
        return start_goal


    def get_neighbors(self, current: tuple) -> list:
        x, y = current
        neighbors=[]

        if y-1 >= 0:
            neighbors.append((x, y-1))
        if y+1 < self.width:
            neighbors.append((x, y+1))
        if x-1 >= 0:
            neighbors.append((x-1, y))
        if x+1 < self.height:
            neighbors.append((x+1, y))

        return neighbors



    def dijksta(self) -> list:
        sx, sy = self.start

        distance = [[float('inf')] * self.width for _ in range(self.height)]
        is_visited = [[False] * self.width for _ in range(self.height)]
        previous_nodes=[[None] * self.width for _ in range(self.height)]

        distance[sx][sy] = 0


        unvisited = []
        heapq.heappush(unvisited, (0, (sx, sy)))

        while unvisited:
            current = heapq.heappop(unvisited)[1]
            x, y = current

            if is_visited[x][y]:
                continue
            is_visited[x][y] = True

            if (x, y) == self.goal:
                break

            neighbors = self.get_neighbors(current)
            for neighbor in neighbors:
                nx, ny = neighbor

                if is_visited[nx][ny]:
                    continue

                dist_cost = self.calculate_distance(neighbor, current)
                if distance[nx][ny] > distance[x][y] + dist_cost:
                    distance[nx][ny] = distance[x][y] + dist_cost
                    previous_nodes[nx][ny] = (x, y)
                    heapq.heappush(unvisited, (distance[nx][ny], (nx, ny)))

        path_cost = distance[self.goal[0]][self.goal[1]]
        return previous_nodes, path_cost


    def reconstruct_path(self) -> set:
        path = set()
        x, y = self.goal
        while self.previous[x][y] is not None:
            path.add((x, y))
            x, y = self.previous[x][y]
        path.add((x, y))
        return path


    def print_path(self):
        path = self.reconstruct_path()
        for x in range(self.height):
            row = ""
            for y in range(self.width):
                if (x, y) in path:
                    row += self.board[x][y]
                else:
                    row += ' '
            print(row)
        print(f"Cost of path: {self.path_cost}")
