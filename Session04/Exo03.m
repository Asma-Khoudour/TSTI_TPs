% --- Define sequences ---
x1 = [1, -2, 1];
x2 = [ones(1,6), zeros(1,1)]; % 1 for n=0:5

% --- Convolution ---
y_conv = conv(x1, x2);

% --- Z-transform using symbolic toolbox ---
syms z
X1_z = x1(1) + x1(2)*z^-1 + x1(3)*z^-2;
X2_z = sum(z.^-(0:5));
Y_z = simplify(X1_z * X2_z);

% --- Plot convolution result ---
stem(0:length(y_conv)-1, y_conv, 'b', 'filled');
title('Convolution Result: x1(n) * x2(n)');
xlabel('n');
ylabel('Amplitude');
grid on;