% Sampling frequency
Fe = 44100;
% Signal duration in seconds
duration = 1;
% Time vector
t = 0:1/Fe:duration;

% Frequencies of the signal components
f0 = 400; f1 = 500; f2 = 1000;

% Generate the composite signal
x = sin(2*pi*f0*t) + 0.7*sin(2*pi*f1*t) + 0.7*sin(2*pi*f2*t);

% Plot the signal
plot(t(1:1000), x(1:1000)); % Display only first 1000 samples
xlabel('Time (s)');
ylabel('Amplitude');
title('Complex Audio Signal');
grid on;

% Listen to the signal
sound(x, Fe);