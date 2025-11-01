% Sampling frequency and time vector
Fe = 44100;
duration = 0.5; % seconds per note
t = 0:1/Fe:duration;

% Reference note A (440 Hz)
F(1) = 440;

% Compute the 12 notes of the chromatic scale
for n = 2:12
    F(n) = F(n-1) * 2^(1/12);
end

% Generate the signal for each note and concatenate
melody = [];
for n = 1:12
    note = sin(2*pi*F(n)*t);
    melody = [melody, note];
end

% --- Play the full melody ---
sound(melody, Fe);

% --- Plot the first note (A4) and zoomed comparison of all notes ---
figure;

% Plot A4 in time domain (full duration)
subplot(3,1,1);
plot(t, sin(2*pi*440*t), 'b');
title('Reference Note A4 (440 Hz) - Full Duration');
xlabel('Time (s)');
ylabel('Amplitude');
grid on;

% Zoom in on first 5 ms of A4
subplot(3,1,2);
t_zoom = t(t <= 0.005);
plot(t_zoom, sin(2*pi*440*t_zoom), 'b');
title('A4 (440 Hz) - Zoomed (First 5 ms)');
xlabel('Time (s)');
ylabel('Amplitude');
grid on;

% Plot all 12 notes (zoomed to 5 ms) on same axes for comparison
subplot(3,1,3);
hold on;
colors = jet(12);
for n = 1:length(F)
    t_zoom = t(t <= 0.005);
    plot(t_zoom, sin(2*pi*F(n)*t_zoom), 'Color', colors(n,:), 'DisplayName', sprintf('%.1f Hz', F(n)));
end
hold off;
legend('show', 'Location', 'northeastoutside');
title('Comparison of 12 Notes (Zoomed 5 ms)');
xlabel('Time (s)');
ylabel('Amplitude');
grid on;