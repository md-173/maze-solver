from graphics import Cell


class Maze:
    def __init__(
          self,
          x1: int, y1: int,
          num_rows: int, num_cols: int,
          cell_size_x: float, cell_size_y: float,
          win: Window,
       ) -> None:
           self.__x1 = x1
           self.__y1 = y1
           self.__num_rows = num_rows
           self.__num_cols = num_cols
           self.__cell_size_x = cell_size_x
           self.__cell_size_y = cell_size_y
           self.__win = win
           self.__cells = []
           self.create_cells()

    def __create_cells(self):
        for row in self.__num_rows:
            for col in self.__num_cols:
                self.__cells[row][col] = Cell(self.__win)
