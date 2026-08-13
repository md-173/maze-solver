from graphics import Window, Line, Point, Cell

def main() -> None:
    win = Window(800, 600)
    line = Line(Point(50,50), Point(400, 400))
    #win.draw_line(line, "black")
    c1 = Cell(win)
    c1.draw(50,50,30,30)
    c2 = Cell(win)
    c2.draw(100,100,80,80)

    c1.draw_move(c2)

    win.wait_for_close()

main()
