n_000001 = Node("sphere", args = '$fn = 30, $fa = 12, $fs = 2, r = 0.2', inputNodes = [], code_line=10);
n_000002 = Node("multmatrix", args = '[[1, 0, 0, 0], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, 1]]', inputNodes = [n_000001, ], code_line=8);
n_000003 = Node("multmatrix", args = '[[1, 0, 0, 0], [0, 1, 0, -1], [0, 0, 1, 0], [0, 0, 0, 1]]', inputNodes = [n_000001, ], code_line=13);
n_000004 = Node("union", args = '', inputNodes = [n_000002, n_000003, ], code_line=7);
n_000005 = Node("multmatrix", args = '[[1, 0, 0, 1], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]', inputNodes = [n_000004, ], code_line=5);
n_000006 = Node("multmatrix", args = '[[1, 0, 0, -1], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]', inputNodes = [n_000004, ], code_line=21);
n_000007 = Node("group", args = '', inputNodes = [n_000005, n_000006, ], code_line=4);
n_000008 = Node("multmatrix", args = '[[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 1], [0, 0, 0, 1]]', inputNodes = [n_000007, ], code_line=3);
n_000009 = Node("multmatrix", args = '[[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, -1], [0, 0, 0, 1]]', inputNodes = [n_000007, ], code_line=39);
n_000010 = Node("group", args = '', inputNodes = [n_000008, n_000009, ], code_line=2);
n_000011 = Node("hull", args = '', inputNodes = [n_000010, ], code_line=1);
output = n_000011
