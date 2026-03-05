n_000001 = Node("circle", args = '$fn = 32, $fa = 12, $fs = 2, r = 2', inputNodes = [], code_line=3);
n_000002 = Node("multmatrix", args = '[[1, 0, 0, -5], [0, 1, 0, 10], [0, 0, 1, 10], [0, 0, 0, 1]]', inputNodes = [n_000001, ], code_line=2);
n_000003 = Node("square", args = 'size = [1, 2], center = false', inputNodes = [], code_line=6);
n_000004 = Node("multmatrix", args = '[[1, 0, 0, 10], [0, 1, 0, 5], [0, 0, 1, 0], [0, 0, 0, 1]]', inputNodes = [n_000003, ], code_line=5);
n_000005 = Node("polygon", args = 'points = [[0, 0], [1, 0], [2, 1], [3, 3], [2, 4], [-10, 10], [2, 3]], paths = undef, convexity = 1', inputNodes = [], code_line=8);
n_000006 = Node("group", args = '', inputNodes = [n_000002, n_000004, n_000005, ], code_line=1);
n_000007 = Node("text", args = 'text = "blargh", size = 10, spacing = 1, font = "", direction = "ltr", language = "en", script = "Latn", halign = "left", valign = "baseline", $fn = 0, $fa = 12, $fs = 2', inputNodes = [], code_line=11);
n_000008 = Node("multmatrix", args = '[[1, 0, 0, 10], [0, 1, 0, 10], [0, 0, 1, 10], [0, 0, 0, 1]]', inputNodes = [n_000007, ], code_line=10);
n_000009 = Node("text", args = 'text = "extruded", size = 10, spacing = 1, font = "", direction = "ltr", language = "en", script = "Latn", halign = "left", valign = "baseline", $fn = 0, $fa = 12, $fs = 2', inputNodes = [], code_line=14);
n_000010 = Node("linear_extrude", args = 'height = 100, center = false, convexity = 1, scale = [1, 1], $fn = 0, $fa = 12, $fs = 2', inputNodes = [n_000009, ], code_line=13);
n_000011 = Node("group", args = '', inputNodes = [n_000006, n_000008, n_000010, ], code_line=0);
output = n_000011
