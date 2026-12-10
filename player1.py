'''Battleship game'''
import random
import logging
import sys
import time


EMPTY = '0'

ships = [
	{"name": "carrier", "size": 5}, 
	{"name": "battleship", "size": 4}, 
	{"name": "cruiser", "size": 3}, 
	{"name": "submarine", "size": 3}, 
	{"name": "destroyer", "size": 2}
	]
	
num_runs = 1000 #how many times to run the game


def make_grid(x_range = 10, y_range = 10):
	'''10x10grid'''
	'''indexes start at 0'''
	matrix = [[EMPTY for col in range(y_range)] for row in range(x_range)]
	return matrix
	

def print_board(board: list) -> None:
	'''Print the game board.'''
	for row in board:
		print(f"{row}")
		


def try_right(board, ship="carrier", holes=5, rand_row=0, rand_col=0):
	'''Try to place the ship to the right.'''
	# Dimensions (rows, columns)
	rows = len(board)
	cols = len(board[0]) if rows > 0 else 0
	
	logger.debug(f"Looking right {rand_row},{rand_col}...")
	if (cols - rand_col) >= holes: #look right
		no_space = False #reset flag
		logger.debug("There is space to the right.")
		#now verify that it's all empty
		for i in range(0, holes):
			if board[rand_row][rand_col + i] != EMPTY:
				logger.debug(f"Filled right at {rand_row} {rand_col + i}") 
				no_space = True
				break #no need to continue looping once found
		if no_space == False:
			# place the ship
			logger.debug("placing ship right")
			for i in range(holes):
				board[rand_row][rand_col + i] = str(holes)
			no_space = False
	else:
		logger.debug("NO SPACE RIGHT")
		no_space = True		
		
	return(board, no_space)
	

def try_left(board, ship="carrier", holes=5, rand_row=0, rand_col=0):
	'''Try to place the ship to the left.'''
	# Dimensions (rows, columns)
	rows = len(board)
	cols = len(board[0]) if rows > 0 else 0
	
	
	print(f"Looking left  {rand_row},{rand_col}...")
	if (((rand_col+1) - holes) >= 0): #look left
		no_space = False #reset flag
		logger.debug("There is space to the left.")
		for i in range(0, holes):
			if board[rand_row][rand_col - i] != EMPTY:
				logger.debug(f"Filled left at {rand_row} {rand_col - i}") 
				no_space = True
				break
		if no_space == False:
			# place the ship
			logger.debug(f"placing ship left {rand_row} {rand_col}")
			for i in range(holes):
				board[rand_row][rand_col - i] = str(holes)
			no_space = False
	else:
		logger.debug("NO SPACE LEFT")
		no_space = True

	return(board, no_space)
	

def try_up(board, ship="carrier", holes=5, rand_row=0, rand_col=0):
	'''Try to place the ship up.'''
	# Dimensions (rows, columns)
	rows = len(board)
	cols = len(board[0]) if rows > 0 else 0
	
	#no_space = False
	
	logger.debug(f"Looking up  {rand_row},{rand_col}...")
	if ((rand_row+1) - holes) >= 0: #look up
		no_space = False #reset flag
		logger.debug("There is space to up.")
		for i in range(0, holes):
			if board[rand_row - i][rand_col] != EMPTY:
				logger.debug(f"{rand_row} {i}")
				logger.debug(f"Filled up at {rand_row - i} {rand_col}") 
				no_space = True
				break
		if no_space == False:
			# place the ship
			logger.debug(f"placing ship up {rand_row} {rand_col}")
			for i in range(holes):
				board[rand_row - i][rand_col] = str(holes)
			no_space = False
			
	else:
		logger.debug("NO SPACE UP")
		no_space = True
		
	return(board, no_space)
	

def try_down(board, ship="carrier", holes=5, rand_row=0, rand_col=0):
	'''Try to place the ship down.'''
	# Dimensions (rows, columns)
	rows = len(board)
	cols = len(board[0]) if rows > 0 else 0
	
	
	print(f"Looking down  {rand_row},{rand_col} {holes}...")
	if ((rand_row+1) + holes) <= rows: #look down
		no_space = False #reset flag
		logger.debug("There is space down.")
		for i in range(0, holes):
			if board[rand_row + i][rand_col] != EMPTY:
				logger.debug(f"Filled down at {rand_row + i} {rand_col}") 
				no_space = True
				break
		if no_space == False:
			# place the ship
			logger.debug(f"placing ship down {rand_row} {rand_col}")
			for i in range(holes):
				board[rand_row + i][rand_col] = str(holes)
			no_space = False
			
	else:
		logger.debug("NO SPACE DOWN")
		no_space = True
	
	return(board, no_space)
	
			
	
def add_a_ship(board, ship="carrier", size=5):
	'''Add one ship to the game board.'''
	# Dimensions (rows, columns)
	rows = len(board)
	cols = len(board[0]) if rows > 0 else 0

	#print((rows, cols))  

	directions = ['right','left','up','down']
	
	
	# Total number of elements
	#total_elements = rows * cols  # Output: 6 (assuming uniform row lengths)
	#print(f"Total elements = {total_elements}")
	
	#place carrier - 5 elements
	
	
	#direction = random.choice(directions)
	
	'''testing
	rand_row = 5 #testing
	rand_col = 3 #testing
	board[1][3] = 'x'
	board[4][6] = 'x'
	board[5][6] = 'x'
	board[3][6] = 'x'
	#board[3][3] = 'x'
	'''
	
	#print(f"RandRow = {rand_row}  RandCol = {rand_col} ")
	
	holes = size
	
	no_space = True
	
	while no_space:
		#get a random location
		rand_row = random.randint(0, rows-1)
		rand_col = random.randint(0, cols-1)
		
		random.shuffle(directions) #randomize directions
		
		for direction in directions:
			if (direction == 'right'):
				board, no_space = try_right(board, ship, size, rand_row, rand_col)
				logger.debug(f"no_space after right: {no_space}\n")
				if not no_space: #success
					break
			elif (direction == 'left'):		
				board, no_space = try_left(board, ship, size, rand_row, rand_col)
				logger.debug(f"no_space after left: {no_space}\n")
				if not no_space: #success
					break
			elif (direction == 'up'):
				board, no_space = try_up(board, ship, size, rand_row, rand_col)
				logger.debug(f"no_space after up: {no_space}\n")
				if not no_space: #success
					break
			elif (direction == 'down'):
				board, no_space = try_down(board, ship, size, rand_row, rand_col)
				logger.debug(f"no_space after down: {no_space}\n")
				if not no_space: #success
					break
			else:
				logger.error(f"Invalid direction {direction}")
	
	logger.warning(f"No_Space = {no_space}")
			
	
	
	#print(board)
	return(board)
	
	
	
def add_ships(board) -> None:
	'''Add all ships to the game board.'''
	'''Carrier, which has five holes
		Battleship, which has four holes
		Cruiser, which has three holes
		Submarine, which has three holes
		Destroyer, which has two holes'''
	
	# Dimensions (rows, columns)
	rows = len(board)
	cols = len(board[0]) if rows > 0 else 0

	#print((rows, cols))  # Output: (2, 3)
	
	#ships = [{"name": "cruiser", "size": 3}]
	for ship in ships:
		logger.info(f"Placing {ship['name']}  {ship['size']} ")
		
		board = add_a_ship(board, ship['name'], ship['size'])
		

def get_board_dimensions(board) -> tuple:
	'''Computes and returns the dimensions of a game board (matrix).'''
	# Dimensions (rows, columns)
	rows = len(board)
	cols = len(board[0]) if rows > 0 else 0
	
	return(rows,cols)
	
	
		
def get_positions(board) -> list:
	'''Get a list of all possible positions on the game board.'''
	rows, cols = get_board_dimensions(board)
	position_list = []
	
	for row in range(rows):
		for column in range(cols):
			if board[row][column] != EMPTY:
				#logger.debug(f"{row},{column} : {board[row][column]}")
				position_tuple = (row, column)
				position_list.append(position_tuple)
				
	return position_list
		

def fire(board, position:tuple) -> bool:
	'''Fire a shot on the board.  Return True for HIT.'''
	row = position[0]
	col = position[1]
	#print(f"ROW: {row}   COL: {col}")
	if board[row][col] != EMPTY:
		return True #HIT
	else:
		return False  #MISS
	
	
	
def auto_attack(board, position_list) -> list:
	'''Automatically keep firing until all are sunk.'''
	'''Purely random for now.'''
	rows, cols = get_board_dimensions(board)
	shot_list = []
	possible_shots = []
	
	for row in range(rows):
		for column in range(cols):
			position_tuple = (row, column)
			possible_shots.append(position_tuple)
	
	#print(possible_shots)
	random.shuffle(possible_shots) #randomize possible shots - not good, but works
	
	for shot in possible_shots:
		hit = fire(board,shot)
		shot_list.append(shot)
		if hit:
			logger.debug(f"HIT at {shot}")
			position_list.remove((shot[0],shot[1]))
		if len(position_list) <= 0: #done
			break
		
	#print(f"PositionList: {position_list}")
	return shot_list


if __name__ == "__main__":
	'''Main area that calls the rest.'''
	
	logger = logging.getLogger(__name__)
	logger.setLevel(logging.INFO)

	handler = logging.StreamHandler(sys.stdout)
	handler.setFormatter(logging.Formatter("%(name)s - %(levelname)s - %(message)s"))
	logger.addHandler(handler)

	#logger.debug("This also goes to stdout")
    
	logger.info(f"Welcome to battleship.")


	
	total_shot_count = 0
    
	start = time.perf_counter()
	for run in range(num_runs):
		p1_board = make_grid()
		p2_board = make_grid()
		
		#print_board(board)
		#board[0][1] = 'x' #row 0 column 1
		
		
		
		#start = time.perf_counter()
		add_ships(p1_board)
		#end = time.perf_counter()

		#logger.debug(f"Elapsed time: {end - start:.4f} seconds")
		
		print_board(p1_board)
		print('\n')
		
		p1_shot_list = [] #coordinates of all the shots taken
		p1_position_list = [] #coordinates of all ships
		
		p1_position_list = get_positions(p1_board)
		logger.debug(p1_position_list)
		logger.debug(f"Length: {len(p1_position_list)}")
		
		'''
		max_shots = 0
		while (len(p1_position_list) > 0) and max_shots < 1000:
			print(f"Fire!")
			p1_shot_list = auto_attack(p1_board)
			max_shots += 1
		'''
		p1_shot_list = auto_attack(p1_board, p1_position_list)
		logger.debug(f"P1_SHOT_LIST: {p1_shot_list}")
		logger.debug(f"Shots taken: {len(p1_shot_list)}")
		total_shot_count += len(p1_shot_list)
		
		
	end = time.perf_counter()
	logger.info(f"Elapsed time: {end - start:.4f} seconds")
	logger.info(f"Average shots: {total_shot_count / num_runs}")
	
