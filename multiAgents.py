# multiAgents.py
# --------------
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


from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState


class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState: GameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legalMoves[chosenIndex]

    def evaluationFunction(self, currentGameState: GameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]

        "*** YOUR CODE HERE ***"
        from util import manhattanDistance

        #apostasi apo ola ta fagita-me manhattan distance
        foodlist=newFood.asList()
        if foodlist:
            minfood_apostasi=min([manhattanDistance(newPos, food) for food in foodlist])
        else:
            minfood_apostasi=0  #an den exei meinei fagito, to epipedo exei sxedon kerdithei (win state)


        #apostasi apo ta fandasmata
        ghostapostasis=[manhattanDistance(newPos, ghost.getPosition()) for ghost in newGhostStates]
        minghost_apostasi=min(ghostapostasis)

        #vathmologia tis katastasis-opos orizete apo to paixnidi
        score=successorGameState.getScore()

        #Kritiria axiologisis

        #1)entharinsi gia na plisiasi sto fagito
        if minfood_apostasi>0:
            score+=1.0/minfood_apostasi  #oso pio konda,toso to kalitero

        #2)apotropi ton kiniseon pou plisiazoun poli epikindina ta fandasmata
        if minghost_apostasi>0:
            if minghost_apostasi<2:  #an einai poli konda->poli megali poini
                score-=10
            else: 
                score-=1.0/minghost_apostasi #an einai metria konda->mikri poini

        #3)epivraveusi otan o pacman troi fagito
        if currentGameState.getNumFood()>successorGameState.getNumFood():
            score+=10

        #4)an iparxoun fovismena fandasmata, tote entharinno to kinigi tous
        for i in range(len(newGhostStates)):
            if newScaredTimes[i]>0:
                score+=5.0/(ghostapostasis[i]+1)


        #epistrefo tin sinoliki vathmologia gia tin energeia
        return score
        #return successorGameState.getScore()



def scoreEvaluationFunction(currentGameState: GameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()



class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)



class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        gameState.getLegalActions(agentIndex):
        Returns a list of legal actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessor(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """
        "*** YOUR CODE HERE ***"

        #anadromiki sinartisi minimax
        def minimax(agentIndex,depth,state):

            #an eftasa se katastasi nikis, ittas, ii sto max vathos
            if state.isWin() or state.isLose() or depth==self.depth:
                return self.evaluationFunction(state)

            #an einai i sira tou pacman
            if agentIndex==0:
                #oles oi nomimes kinisis tou pacman
                legal_actions=state.getLegalActions(agentIndex)

                #ipologizo to apotelesma tis kathe kinisis
                scores=[]
                for action in legal_actions:
                    successor=state.generateSuccessor(agentIndex,action)
                    score=minimax(1,depth,successor)  #o epomenos einai to 1o fandasma
                    scores.append(score)

                #epistrefo to max skor
                return max(scores)


            #an einai i sira kapoiou fandasmatos
            else:
                legal_actions=state.getLegalActions(agentIndex)
                scores=[]

                #gia kathe nomimi energeia tou fandasmatos
                for action in legal_actions:
                    successor=state.generateSuccessor(agentIndex,action)

                    #elegxo an iparxoun perissotera fandasmata
                    next_agent=agentIndex+1
                    next_depth=depth
                    if next_agent==state.getNumAgents():
                        #an itan to telefteo fandasma, afxano to vathos kai xanapaizi o pacman
                        next_agent=0
                        next_depth+=1


                    #ipologizo tin elaxisti timi
                    score=minimax(next_agent,next_depth,successor)
                    scores.append(score)

                return min(scores)


        #o pacman epilegi tin kinisi pou exi to max apotelesma tis minimax
        legal_actions=gameState.getLegalActions(0)
        best_score=float('-inf') #arxikopoio me arnitiko apeiro.

        for action in legal_actions:
            successor=gameState.generateSuccessor(0,action)
            score=minimax(1,0,successor)  #xekinaei o 1os exthrikos paiktis
            if score>best_score:
                best_score=score
                best_action=action

        return best_action
        #util.raiseNotDefined()



class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        "*** YOUR CODE HERE ***"

        #sinartisi gia to megisto gia ton pacman
        def maxvalue(state,depth,alpha,beta):

            #an eftasa se katastasi nikis, ittas, ii sto megisto vathos ->tote kano axiologisi
            if state.isWin() or state.isLose() or depth==self.depth:
                return self.evaluationFunction(state)

            v=float('-inf')
            legal_actions=state.getLegalActions(0)  #pacman=agent 0

            for action in legal_actions:
                successor=state.generateSuccessor(0,action)

                #ipologizo tin elaxisti timi gia to 1o fandasma
                v=max(v,minvalue(successor,depth,1,alpha,beta))
                if v>beta:
                    return v
                alpha=max(alpha,v)
            return v



        #sinartisi pou ipologizi tin elaxisti timi gia ta fandasmata
        def minvalue(state,depth,agentIndex,alpha,beta):

            #an eftasa se katastasi nikis ii ittas ->tote kano axiologisi
            if state.isWin() or state.isLose():
                return self.evaluationFunction(state)

            v=float('inf')
            legal_actions=state.getLegalActions(agentIndex)
            num_agents=state.getNumAgents()

            for action in legal_actions:
                successor=state.generateSuccessor(agentIndex,action)

                #an iparxi ki allo fandasma, pao sto epomeno
                if agentIndex<num_agents-1:
                    v=min(v,minvalue(successor,depth,agentIndex+1,alpha,beta))
                else:
                    #allios epistrefo ston pacman kai afxano to vathos
                    v=min(v,maxvalue(successor,depth+1,alpha,beta))

                if v<alpha:
                    return v
                beta=min(beta,v)
            return v


        alpha=float('-inf')
        beta=float('inf')
        best_action=None
        best_score=float('-inf')

        #o pacman xekina me oles tis kinisis pou einai dinates
        for action in gameState.getLegalActions(0):
            successor=gameState.generateSuccessor(0,action)
            v=minvalue(successor,0,1,alpha,beta)

            if v>best_score:
                best_score=v
                best_action=action
            alpha=max(alpha,best_score)

        return best_action
        #util.raiseNotDefined()



class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        "*** YOUR CODE HERE ***"

        #anadromiki sinartisi
        def expectimax(state,agentIndex,depth):

            #an i katastasi einai niki, itta ii eftase sto max vathos
            if depth==self.depth*state.getNumAgents() or state.isWin() or state.isLose():
                #epistrefo to apotelesma tis sinartisis axiologisis
                return self.evaluationFunction(state)

            #ipologizo ton epomeno agent
            next_agent=(agentIndex+1)%state.getNumAgents()
            #an o epomenos agent einai o pacman, afxano to sinoliko vathos
            next_depth=depth+1

            #lista pithanon energion
            legal_actions=state.getLegalActions(agentIndex)

            #an den iparxoun diathesimes energies, epistrefo tin timi axiologisis
            if not legal_actions:
                return self.evaluationFunction(state)

            #an einai o pacman
            if agentIndex==0:
                #epistrefo to max apotelesma apo tis kinisis tou
                return max(expectimax(state.generateSuccessor(agentIndex,action),next_agent,next_depth)
                           for action in legal_actions)

            #an einai fandasma
            else:
                #gia kathe pithani kinisi tou fandasmatos, ipologizo to apotelesma
                values=[expectimax(state.generateSuccessor(agentIndex,action),next_agent,next_depth)
                          for action in legal_actions]

                #epidi ta fandasmata einai tixaia, pairno ton meso oro
                pithanonita=1.0/len(legal_actions)
                expected_value=sum(values)*pithanonita
                return expected_value


        #xekino tin anazitisi gia oles tis energies tou pacman
        actions=gameState.getLegalActions(0)

        #ipologizo tin timi tis kathe energias me vasi to expectimax
        scores=[expectimax(gameState.generateSuccessor(0, action), 1, 1) for action in actions]

        #dialego tin energia me tin max timi
        best_score=max(scores)
        best_indices=[index for index in range(len(scores)) if scores[index]==best_score]

        #an iparxoun perissoteres apo 1 idies kinisis, epilego 1 tixaia
        chosen_index=random.choice(best_indices)
        return actions[chosen_index]
        #util.raiseNotDefined()



def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: <write something here so we know what you did>
    """
    "*** YOUR CODE HERE ***"
    from util import manhattanDistance

    #plirofories gia tin trexousa katastasi
    thesi=currentGameState.getPacmanPosition()
    food=currentGameState.getFood().asList()
    kapsoules=currentGameState.getCapsules()
    ghost_states=currentGameState.getGhostStates()
    score=currentGameState.getScore()

    #an to paixnidi exei idi teliosi
    if currentGameState.isWin():
        return float("inf")
    if currentGameState.isLose():
        return -float("inf")


    #apostasi apo ta fagita
    food_apostasi=[manhattanDistance(thesi,f) for f in food] if food else [1]
    minfood_apostasi=min(food_apostasi)
    food_score=1.0/minfood_apostasi  #oso pio konda, to kalitero

    #apostasi apo ta fandasmata
    ghost_apostasi=[manhattanDistance(thesi, g.getPosition()) for g in ghost_states]
    scaredTimes=[g.scaredTimer for g in ghost_states]

    ghost_penalty=0
    scared_bonus=0

    for i,ghost_apostasi in enumerate(ghost_apostasi):
        if scaredTimes[i]>0:
            #an einai fovismeno fandasma, epivravevo an eimaste konda
            scared_bonus+=200/(ghost_apostasi+1)
        else:
            #an einai energo fandasma, vazo poini an eimaste poli konda
            if ghost_apostasi<2:
                ghost_penalty+=500
            else:
                ghost_penalty+=5.0/ghost_apostasi


    #kapsoules
    kapsoula_score=0
    if kapsoules:
        apostasis_proskapsoules=[manhattanDistance(thesi, c) for c in kapsoules]
        minkapsoules_apostasi=min(apostasis_proskapsoules)
        kapsoula_score+=50.0/minkapsoules_apostasi


    #sindiazo olous tous paragondes me katallila vari
    total_score=(
        score
        +10*food_score
        +scared_bonus
        -ghost_penalty
        +kapsoula_score
        -4*len(food_apostasi) #epivravevo gia ligotero fagito
        -20*len(kapsoules) #epivravevo gia katanalosi kapsoulon
    )

    return total_score
    #util.raiseNotDefined()


# Abbreviation
better = betterEvaluationFunction
