% --- Load the three instrument sounds ---
[guitar, fs_g] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\guitar.wav');
[bass, fs_b]   = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\bass.wav');
[percussion, fs_p] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\drums.wav');

% --- Verify all sampling frequencies match ---
if fs_g ~= fs_b || fs_g ~= fs_p
    error('Sampling frequencies do not match!');
end
fs = fs_g;

% --- Define segment start and end times (in seconds) ---
d = 10; f = 20;

% --- Extract 10-second segments ---
guitar_seg = guitar(fs*d : fs*f);
bass_seg   = bass(fs*d : fs*f);
percussion_seg = percussion(fs*d : fs*f);

% --- Create a ramp and apply to guitar segment ---
L = length(guitar_seg);
ramp = linspace(0, 1, L)';      % Column vector
guitar_ramped = guitar_seg .* ramp;

% --- Plot the ramped sound ---
figure;
plot(guitar_ramped);
title('Guitar Segment Multiplied by Ramp');
xlabel('Samples');
ylabel('Amplitude');
grid on;

% --- Play ramped sound ---
disp('Playing ramped guitar segment...');
sound(guitar_ramped, fs);
pause(length(guitar_ramped)/fs + 1);

% --- Merge ramped guitar with bass and percussion ---
merged = guitar_ramped + bass_seg + percussion_seg;

% --- Play merged sound ---
disp('Playing merged sound (ramped guitar + bass + percussion)...');
sound(merged, fs);