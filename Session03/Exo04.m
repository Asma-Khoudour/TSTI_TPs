% --- Load the three instrument sounds ---
[guitar, fs_g] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\guitar.wav');
[bass, fs_b]   = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\bass.wav');
[percussion, fs_p] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\drums.wav');

% --- Verify sampling frequencies match ---
if fs_g ~= fs_b || fs_g ~= fs_p
    error('Sampling frequencies do not match!');
end
fs = fs_g;

% --- Define segment start and end times ---
d = 10; f = 20;

% --- Extract segments ---
guitar_seg = guitar(fs*d : fs*f);
bass_seg   = bass(fs*d : fs*f);
percussion_seg = percussion(fs*d : fs*f);

% --- Stereo compositions ---
% Ster_1: left = guitar, right = percussion
Ster_1 = [guitar_seg, percussion_seg];

% Ster_2: left = 0.8*guitar, right = 0.2*percussion
Ster_2 = [0.8*guitar_seg, 0.2*percussion_seg];

% Ster_3: three instruments - mix into left and right channels
left_channel  = 0.5*guitar_seg + 0.3*bass_seg;
right_channel = 0.2*guitar_seg + 0.7*percussion_seg;
Ster_3 = [left_channel, right_channel];

% --- Play stereo sounds ---
disp('Playing Ster_1...');
sound(Ster_1, fs);
pause(length(guitar_seg)/fs + 1);

disp('Playing Ster_2...');
sound(Ster_2, fs);
pause(length(guitar_seg)/fs + 1);

disp('Playing Ster_3...');
sound(Ster_3, fs);

% --- Plot left and right channels of Ster_3 ---
t = (0:length(left_channel)-1)/fs;
figure;
subplot(2,1,1); plot(t, left_channel); title('Stereo 3 - Left Channel'); xlabel('Time (s)'); ylabel('Amplitude'); grid on;
subplot(2,1,2); plot(t, right_channel); title('Stereo 3 - Right Channel'); xlabel('Time (s)'); ylabel('Amplitude'); grid on;