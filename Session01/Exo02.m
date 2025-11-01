% Define the discrete index vector
n = -50:50;

% Dirac pulse (impulse)
dirac_pulse = (n == 0);

% Step signal
step_signal = (n >= 0);

% Rectangular window (width = 21 samples)
window_signal = (abs(n) <= 10);

% Gaussian signal
sigma = 10;
gaussian_signal = exp(-(n.^2) / (2*sigma^2));

% Plot all signals
figure;
subplot(4,1,1);
stem(n, dirac_pulse, 'filled');
title('Dirac Pulse');
xlabel('n'); ylabel('Amplitude');

subplot(4,1,2);
stem(n, step_signal, 'filled');
title('Step Signal');
xlabel('n'); ylabel('Amplitude');

subplot(4,1,3);
stem(n, window_signal, 'filled');
title('Rectangular Window');
xlabel('n'); ylabel('Amplitude');

subplot(4,1,4);
plot(n, gaussian_signal, 'LineWidth', 1.2);
title('Gaussian Signal');
xlabel('n'); ylabel('Amplitude');
grid on;