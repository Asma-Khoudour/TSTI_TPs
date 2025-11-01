% --- Load two audio signals ---
[x1, fs1] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav');
[x2, fs2] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\battement.wav');

% --- Ensure same length (optional: truncate the longer one) ---
min_len = min(length(x1), length(x2));
x1 = x1(1:min_len);
x2 = x2(1:min_len);

% --- Auto-correlation ---
[autocorr_x1, lags1] = xcorr(x1, 'coeff'); 
figure;
plot(lags1, autocorr_x1);
title('Auto-correlation of Sunday.wav');
xlabel('Lag');
ylabel('Correlation coefficient');
grid on;

% --- Cross-correlation ---
[crosscorr_x1x2, lags2] = xcorr(x1, x2, 'coeff');
figure;
plot(lags2, crosscorr_x1x2);
title('Cross-correlation: Sunday.wav vs Heartbeat');
xlabel('Lag');
ylabel('Correlation coefficient');
grid on;