% File path
sundayFile = fullfile('C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav');

% Read the audio file
[y, Fe] = audioread(sundayFile);
info = audioinfo(sundayFile);

% Display main characteristics
fprintf('Sampling Frequency (Fe): %d Hz\n', Fe);
fprintf('Number of Samples: %d\n', length(y));
fprintf('Quantization (Bits per Sample): %d bits\n', info.BitsPerSample);

% Time duration
duration = length(y) / Fe;
fprintf('Duration: %.2f seconds\n', duration);