% --- Load the three instrument sounds ---
[guitar, fs_g] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\guitar.wav');
[bass, fs_b]   = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\bass.wav');
[percussion, fs_p] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\drums.wav');

% --- Check that all have the same sampling frequency ---
if fs_g ~= fs_b || fs_g ~= fs_p
    error('Sampling frequencies of the files do not match!');
end
fs = fs_g;

% --- Define start and end times (in seconds) ---
d = 10;  % start at 10 seconds
f = 20;  % end at 20 seconds

% --- Extract 10-second segments from each signal ---
guitar_seg = guitar(fs*d : fs*f);
bass_seg   = bass(fs*d : fs*f);
percussion_seg = percussion(fs*d : fs*f);

% --- Check sizes ---
fprintf('Guitar segment size: %d samples\n', length(guitar_seg));
fprintf('Bass segment size: %d samples\n', length(bass_seg));
fprintf('Percussion segment size: %d samples\n', length(percussion_seg));

if length(guitar_seg) == length(bass_seg) && length(bass_seg) == length(percussion_seg)
    disp('All three segments have identical sizes ');
else
    disp('Segments do not have the same size');
end

% --- Plot the three segments ---
figure('Name','Extracted Instrument Segments','Position',[200 200 900 700]);
subplot(3,1,1); plot(guitar_seg); title('Guitar Segment (10–20s)'); ylabel('Amplitude'); grid on;
subplot(3,1,2); plot(bass_seg); title('Bass Segment (10–20s)'); ylabel('Amplitude'); grid on;
subplot(3,1,3); plot(percussion_seg); title('Percussion Segment (10–20s)'); xlabel('Samples'); ylabel('Amplitude'); grid on;

% --- Play the segments sequentially ---
disp('Playing Guitar Segment...');
sound(guitar_seg, fs);
pause(length(guitar_seg)/fs + 1);

disp('Playing Bass Segment...');
sound(bass_seg, fs);
pause(length(bass_seg)/fs + 1);

disp('Playing Percussion Segment...');
sound(percussion_seg, fs);
pause(length(percussion_seg)/fs + 1);
