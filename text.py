n_000001 = Node("text", args = 'text = "Hello", size = 3.8, spacing = 1, font = "DejaVu Sans Mono:style=Bold", direction = "ltr", language = "en", script = "Latn", halign = "left", valign = "baseline", $fn = 0, $fa = 12, $fs = 2', inputNodes = [], code_line=2);
n_000002 = Node("linear_extrude", args = 'height = 100, center = false, convexity = 1, scale = [1, 1], $fn = 0, $fa = 12, $fs = 2', inputNodes = [n_000001, ], code_line=1);
output = n_000002
