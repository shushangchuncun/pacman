# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print "Start:", problem.getStartState()
    print "Is the start a goal?", problem.isGoalState(problem.getStartState())
    print "Start's successors:", problem.getSuccessors(problem.getStartState())
    """
    "*** YOUR CODE HERE ***"
    #print "Start:", problem.getStartState()
    #print "Is the start a goal?", problem.isGoalState(problem.getStartState())
    #print "Start's successors:", problem.getSuccessors(problem.getStartState())
    stack = util.Stack()
    stack.push((problem.getStartState(), []))
    visited = []

    while True:
        state, path = stack.pop()
        if problem.isGoalState(state):
            return path
        if state in visited:
            continue
        visited.append(state)

        for next_state, action, _ in problem.getSuccessors(state):
            stack.push((next_state, path + [action]))
    return []

def breadthFirstSearch(problem):
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    queue = util.Queue()
    queue.push((problem.getStartState(), []))
    visited = []

    while True:
        state, path = queue.pop()
        if problem.isGoalState(state):
            return path
        if state in visited:
            continue
        visited.append(state)

        for next_state, action, _ in problem.getSuccessors(state):
            queue.push((next_state, path + [action]))
    return []

def uniformCostSearch(problem):
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    queue = util.PriorityQueue()
    queue.push((problem.getStartState(), []), 0)
    visited = []

    while not queue.isEmpty():
        state, path = queue.pop()
        if state in visited:
            continue
        if problem.isGoalState(state):
            return path
        visited.append(state)

        for next_state, action, _ in problem.getSuccessors(state):
            next_path = path + [action]
            queue.push((next_state, next_path), problem.getCostOfActions(next_path))
    return []

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    import heapq
    openlist = util.PriorityQueue()
    openlist.push((problem.getStartState(), []), 0)
    clostlist = []

    while not openlist.isEmpty():
        state, path = openlist.pop()
        clostlist.append((state, problem.getCostOfActions(path) + heuristic(state, problem)))
        if problem.isGoalState(state):
            return path

        for next_state,action,cost in problem.getSuccessors(state):
            next_path = path + [action]
            next_cost = problem.getCostOfActions(next_path) + heuristic(next_state, problem)
            for index, (old_state,old_cost) in enumerate(clostlist):
                if next_state == old_state:
                    if next_cost < old_cost:
                        del clostlist[index]
                        openlist.push((next_state, next_path), next_cost)
                    break   
            else:
                for index, (p, c, i) in enumerate(openlist.heap):
                    if next_state == i[0]:
                        if next_cost < p:
                            openlist.heap[index] = (next_cost, c, (next_state, next_path))
                            heapq.heapify(openlist.heap)
                        break
                else:
                    openlist.update((next_state, path + [action]), next_cost)
    return []

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
