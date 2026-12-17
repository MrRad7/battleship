'''Battleship game'''
import logging
import random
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
	
num_runs = 1 #how many times to run the game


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
	_rows, cols = get_board_dimensions(board)
	
	logger.debug(f"Looking right {rand_row},{rand_col}...")
	if (cols - rand_col) >= holes: #look right
		no_space = False #reset flag
		logger.debug("There is space to the right.")
		#now verify that it's all empty
		for i in range(holes):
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
	#rows, cols = get_board_dimensions(board)
	
	
	print(f"Looking left  {rand_row},{rand_col}...")
	if (((rand_col+1) - holes) >= 0): #look left
		no_space = False #reset flag
		logger.debug("There is space to the left.")
		for i in range(holes):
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
	#rows, _cols = get_board_dimensions(board)
	
	#no_space = False
	
	logger.debug(f"Looking up  {rand_row},{rand_col}...")
	if ((rand_row+1) - holes) >= 0: #look up
		no_space = False #reset flag
		logger.debug("There is space to up.")
		for i in range(holes):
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
	rows, _cols = get_board_dimensions(board)
	
	
	print(f"Looking down  {rand_row},{rand_col} {holes}...")
	if ((rand_row+1) + holes) <= rows: #look down
		no_space = False #reset flag
		logger.debug("There is space down.")
		for i in range(holes):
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
	rows, cols = get_board_dimensions(board)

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
	
	return board[row][col] != EMPTY 
	
	
	
	
def random_attack(board, position_list) -> list:
	'''Automatically keep firing until all are sunk.'''
	'''Purely random for now.'''
	rows, cols = get_board_dimensions(board)
	shot_list = []
	possible_shots = []
	
	for row in range(rows):
		for column in range(cols):
			position_tuple = (row, column)
			possible_shots.append(position_tuple)  #10x10 = 100 possible shots
	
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


def fire_up(board, shot) -> bool:
	'''Determine if a hit up is True'''
	rows, cols = get_board_dimensions(board)
	#print(f"Board size: {rows}, {cols}")
	row = shot[0]
	col = shot[1]
	
	#shot = ((row -1), col)
	print(f"Shot:  {row}  {col}")
	if row < rows:
		hit = fire(board,shot)
		return True
	else:
		return False
		
	
	
	
def semi_random_attack(board, position_list) -> list:
	'''Random fire until hit, then search up,down,left,right to sink the ship.'''
	
	rows, cols = get_board_dimensions(board)
	shot_list = []
	possible_shots = []
	
	print(f"PositionList: {position_list}")
	
	for row in range(rows):
		for column in range(cols):
			position_tuple = (row, column)
			possible_shots.append(position_tuple)  #10x10 = 100 possible shots
			
	#print(possible_shots)
	random.shuffle(possible_shots) #randomize possible shots - not good, but works
	
	
	#shot_len = len(possible_shots)
	i = (len(possible_shots) - 1)
	
	#starting_len = len(possible_shots)
	while ((i > 0) and (len(position_list) >= 0)):
		print(f"Index: {i} {len(possible_shots)}")
		shot = possible_shots[i]
		print(f"Index: {i}  Shot:{possible_shots[i]}")
		
		
		hit = fire(board,possible_shots[i])
		shot_list.append(possible_shots[i])
		
		if hit:
			print(f"Hit at {possible_shots[i]}")
			
			
			#try firing up
			up_index = 1
			#shot = ((possible_shots[i][0] + index), possible_shots[i][1]) #row, col
			while (i < len(possible_shots)) and (fire_up(board, ((possible_shots[i][0] - up_index), possible_shots[i][1]))):
				#print(f"possible_shots[{i}][0] - {up_index}")
				print(f"fire_up hit at {((possible_shots[i][0] - up_index), possible_shots[i][1])}")
				
				#remove from possible_shots
				row = (possible_shots[i][0] - up_index)
				col = possible_shots[i][1]
				print(f"Removing: {((possible_shots[i][0] - up_index), possible_shots[i][1])}")
				print(f"Removing: {row},{col}")
				try:
					position_list.remove((row,col))
				except ValueError as e:
					print(f"position_list Error:  {e}")
					print(position_list)
					
				try:
					possible_shots.remove((row,col))
				except ValueError as e:
					print(f"possible_shots Error:  {e}")
					print(possible_shots)
				
				up_index += 1
				
		else:
			print(f"MISS {i}")
			possible_shots.pop(i)
			print(len(possible_shots))
				
		#i -= 1
		i = len(possible_shots) - 1
		print(f"I: {i}")
		
		
		
	print(f"Possible shots left: {possible_shots}")
	print(f"HITS left: {position_list}")
	return shot_list
	
	
if __name__ == "__main__":
	'''Main area that calls the rest.'''
	
	logger = logging.getLogger(__name__)
	logger.setLevel(logging.DEBUG)

	handler = logging.StreamHandler(sys.stdout)
	handler.setFormatter(logging.Formatter("%(name)s - %(levelname)s - %(message)s"))
	logger.addHandler(handler)

	#logger.debug("This also goes to stdout")
    
	logger.info("Welcome to battleship.")


	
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
		#p1_shot_list = random_attack(p1_board, p1_position_list)
		p1_shot_list = semi_random_attack(p1_board, p1_position_list)
		
		#logger.debug(f"P1_SHOT_LIST: {p1_shot_list}")
		#logger.debug(f"Shots taken: {len(p1_shot_list)}")
		total_shot_count += len(p1_shot_list)
		
		
	end = time.perf_counter()
	logger.info(f"Elapsed time: {end - start:.4f} seconds")
	logger.info(f"Average shots: {total_shot_count / num_runs}")
	
