% Define parameters
x = -pi:0.001:pi;
u = sin((pi/4)*x);
v = cos((pi/4)*x);

% Sampling frequency for playback
Fe = 44100; 

% Add random noise
noise_amplitude = 0.3;
noise = noise_amplitude * randn(size(u));
u_noisy = u + noise;
v_noisy = v + noise;

% Plot original and noisy signals
figure;
subplot(2,1,1);
plot(x, u_noisy, 'r--', 'LineWidth', 1);hold on;
plot(x, u, 'b', 'LineWidth', 1.2); 
title('Signal u(x) with Added Noise');
xlabel('x'); ylabel('Amplitude');
legend('Original u(x)', 'Noisy u(x)');
grid on;

subplot(2,1,2);
plot(x, v_noisy, 'm--', 'LineWidth', 1); hold on;
plot(x, v, 'g', 'LineWidth', 1.2); 
title('Signal v(x) with Added Noise');
xlabel('x'); ylabel('Amplitude');
legend('Original v(x)', 'Noisy v(x)');
grid on;

% Listen to the original and noisy signals
disp('Playing original u(x)...');
sound(u, Fe);
pause(2);
disp('Playing noisy u(x)...');
sound(u_noisy, Fe);

pause(3);

disp('Playing original v(x)...');
sound(v, Fe);
pause(2);
disp('Playing noisy v(x)...');
sound(v_noisy, Fe);