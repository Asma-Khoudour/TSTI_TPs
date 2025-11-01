% --- MATLAB Implementation ---

% Define input signal and impulse response
x = [1, 2, 3, 1];
h = [1, 2, 1, -1];

% Compute convolution manually (step by step)
y_manual = zeros(1, length(x)+length(h)-1);
for n = 1:length(y_manual)
    for k = 1:length(x)
        if (n-k+1 > 0) && (n-k+1 <= length(h))
            y_manual(n) = y_manual(n) + x(k)*h(n-k+1);
        end
    end
end

% Compute convolution using MATLAB's built-in function
y_conv = conv(x, h);

% Display results
disp('Manual Convolution Result:');
disp(y_manual);
disp('MATLAB conv Result:');
disp(y_conv);

% Plot for comparison
figure;
stem(0:length(y_conv)-1, y_conv, 'r', 'filled'); hold on;
stem(0:length(y_manual)-1, y_manual, 'b');
legend('MATLAB conv', 'Manual Convolution');
xlabel('n'); ylabel('Amplitude');
title('Convolution of x(n) and h(n)');
grid on;
