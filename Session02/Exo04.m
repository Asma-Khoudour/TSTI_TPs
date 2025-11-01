% --- Load the Sunday.wav file ---
[y, Fs] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav');

% --- Reverse the signal ---
% Use flipud (flip up-down) because audio signals are column vectors
y_reversed = flipud(y);

% --- Plot the original and reversed signals ---
figure('Name', 'Reverse Effect on Audio Signal', 'Position', [200 200 800 500]);

subplot(2,1,1);
plot(y);
title('Original Signal - Sunday.wav');
xlabel('Samples');
ylabel('Amplitude');
grid on;

subplot(2,1,2);
plot(y_reversed);
title('Reversed Signal');
xlabel('Samples');
ylabel('Amplitude');
grid on;

% --- Play both sounds for comparison ---
disp('Playing original sound...');
sound(y, Fs);
pause(length(y)/Fs + 1);

disp('Playing reversed sound...');
sound(y_reversed, Fs);
