% Define each sound file path
sundayFile     = fullfile('C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav');
heartFile      = fullfile('C:\Users\dell\Documents\M1\TS\souds_Master\battement.wav');
rainFile       = fullfile('C:\Users\dell\Documents\M1\TS\souds_Master\orage et pluie.wav');
bassFile       = fullfile('C:\Users\dell\Documents\M1\TS\souds_Master\bass.wav');
percussionFile = fullfile('C:\Users\dell\Documents\M1\TS\souds_Master\drums.wav');
guitarFile     = fullfile('C:\Users\dell\Documents\M1\TS\souds_Master\guitar.wav');

% Create a list of files
files = {sundayFile, heartFile, rainFile, ...
          bassFile, percussionFile, guitarFile};

% Loop through and process each file
for i = 1:length(files)
    % Read the audio file
    [y, fs] = audioread(files{i});

    % Time vector
    t = (0:length(y)-1)/fs;

    % Extract just the filename (without folder)
    [~, filename, ext] = fileparts(files{i});

    % Plot the waveform
    figure;
    plot(t, y);
    title(['Waveform of ', filename, ext]);
    xlabel('Time (s)');
    ylabel('Amplitude');
    grid on;

    % Play the sound
    sound(y, fs);
    pause(length(y)/fs + 1); % Wait until playback finishes
end
