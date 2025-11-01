% --- Load the three instrument sounds ---
[guitar, fs_g] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\guitar.wav');
[bass, fs_b]   = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\bass.wav');
[percussion, fs_p] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\drums.wav');

% --- Check that all have the same sampling frequency ---
if fs_g ~= fs_b || fs_g ~= fs_p
    error('Sampling frequencies of the files do not match!');
end
fs = fs_g;

% --- Define start and end times (in seconds) for segmentation ---
d = 10;  % start at 10 seconds
f = 20;  % end at 20 seconds

% --- Extract segments from each signal ---
guitar_seg     = guitar(fs*d : fs*f);
bass_seg       = bass(fs*d : fs*f);
percussion_seg = percussion(fs*d : fs*f);

% --- Check segment sizes ---
fprintf('Guitar segment size: %d samples\n', length(guitar_seg));
fprintf('Bass segment size: %d samples\n', length(bass_seg));
fprintf('Percussion segment size: %d samples\n', length(percussion_seg));

% --- Verify identical segment sizes ---
if length(guitar_seg) == length(bass_seg) && length(bass_seg) == length(percussion_seg)
    disp('All three segments have identical sizes.');
else
    disp('Segments do not have the same size.');
end

% --- Perform compositions ---
Comp1 = guitar_seg + bass_seg;
Comp2 = guitar_seg + bass_seg + percussion_seg;
alpha = 0.7; beta = 0.5; delta = 0.3;
Comp3 = alpha*guitar_seg + beta*bass_seg + delta*percussion_seg;

% --- Plot compositions ---
figure('Name','Audio Compositions','Position',[200 200 900 800]);
subplot(3,1,1); plot(Comp1); title('Composition 1: Guitar + Bass'); ylabel('Amplitude'); grid on;
subplot(3,1,2); plot(Comp2); title('Composition 2: Guitar + Bass + Percussion'); ylabel('Amplitude'); grid on;
subplot(3,1,3); plot(Comp3); title(sprintf('Composition 3: Weighted Mix (%.1f, %.1f, %.1f)', alpha, beta, delta)); xlabel('Samples'); ylabel('Amplitude'); grid on;

% --- Play compositions sequentially ---
disp('Playing Composition 1...');
sound(Comp1, fs); pause(length(Comp1)/fs + 1);

disp('Playing Composition 2...');
sound(Comp2, fs); pause(length(Comp2)/fs + 1);

disp('Playing Composition 3...');
sound(Comp3, fs); pause(length(Comp3)/fs + 1);
