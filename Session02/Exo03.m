% Read the original sound
[y, fs] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav');

% --- Play original sound ---
disp('Playing original sound...');
sound(y, fs);
pause(length(y)/fs + 1);

% --- Downsampling ---
N = 2; % Downsample factor
y_down = downsample(y, N);
fs_down = fs / N;

disp('Playing downsampled sound...');
sound(y_down, fs_down);
pause(length(y_down)/fs_down + 1);

% --- Upsampling (from the downsampled signal) ---
y_up = upsample(y_down, N);
fs_up = fs; % Back to original sampling frequency

disp('Playing upsampled sound...');
sound(y_up, fs_up);

% --- Display results ---
fprintf('\n--- Sampling Info ---\n');
fprintf('Original Sampling Frequency: %d Hz\n', fs);
fprintf('Downsampled Sampling Frequency: %d Hz\n', fs_down);
fprintf('Upsampled Sampling Frequency: %d Hz\n', fs_up);
fprintf('Original Length: %d samples\n', length(y));
fprintf('Downsampled Length: %d samples\n', length(y_down));
fprintf('Upsampled Length: %d samples\n\n', length(y_up));

% --- Plot comparison ---
t_orig = (0:length(y)-1)/fs;
t_down = (0:length(y_down)-1)/fs_down;
t_up   = (0:length(y_up)-1)/fs_up;

figure('Name','Downsampling and Upsampling Comparison','Position',[200 200 900 700]);

subplot(3,1,1);
plot(t_orig(1:500), y(1:500), 'b'); % zoom in to first 500 samples
title('Original Signal (Zoomed View)');
xlabel('Time (s)');
ylabel('Amplitude');
grid on;

subplot(3,1,2);
plot(t_down(1:250), y_down(1:250), 'r');
title('Downsampled Signal (Fewer Samples)');
xlabel('Time (s)');
ylabel('Amplitude');
grid on;

subplot(3,1,3);
stem(t_up(1:500), y_up(1:500), 'k', 'Marker','none');
title('Upsampled Signal (Zeros Inserted)');
xlabel('Time (s)');
ylabel('Amplitude');
grid on;
