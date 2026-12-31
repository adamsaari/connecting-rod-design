clear; clc; close all

% Loads (N) and shank length (mm)
F_squeeze = 5960;
F_stretch = 3700;      % estimate at the bottom of the shank, with rod mass
L = 94;

% SCM420 steel (MPa)
Sy = 785;  Sf = 195;  E = 205000;

% From FEA: pocket-end peak / mid-shank stress
Kt = 92.1/59.5;

w = 2.5;               % wall thickness (mm)
results = [];

for h = 10:0.5:15
    for b = 8:0.5:12

        % Area of the I-shape: two flanges + the web
        A = 2*w*b + (h - 2*w)*w;

        % Peak stresses at the pocket ends (MPa)
        s_squeeze = Kt*F_squeeze/A;
        s_stretch = Kt*F_stretch/A;

        SF_yield = Sy/max(s_squeeze, s_stretch);

        % Fatigue: amplitude is half the total swing
        s_amp = (s_squeeze + s_stretch)/2;
        SF_fatigue = Sf/s_amp;

        % Buckling in both directions (Johnson)
        I1 = (b*h^3 - (b-w)*(h-2*w)^3)/12;
        I2 = (2*w*b^3 + (h-2*w)*w^3)/12;
        P1 = A*(Sy - (Sy*L/(2*pi*sqrt(I1/A)))^2/E);
        P2 = A*(Sy - (Sy*(L/2)/(2*pi*sqrt(I2/A)))^2/E);
        SF_buckling = min(P1, P2)/F_squeeze;

        % Rough mass (g): 121.14 g baseline minus shank metal removed
        mass = 121.14 - (99 - A)*60*0.00785;

        results = [results; h b A mass SF_yield SF_fatigue SF_buckling];
    end
end

% Keep only the designs that pass, lightest first
pass = results(:,5) >= 2 & results(:,6) >= 1.5 & results(:,7) >= 5;
good = sortrows(results(pass,:), 4);

names = {'h','b','area','mass','SF_yield','SF_fatigue','SF_buckling'};
disp(array2table(good(1:8,:), 'VariableNames', names))
fprintf('%d of %d designs pass\n', size(good,1), size(results,1))

figure
scatter(results(~pass,4), results(~pass,6), 'r', 'filled'); hold on
scatter(results(pass,4), results(pass,6), 'b', 'filled')
yline(1.5, '--');
xlabel('Estimated mass (g)'); ylabel('Fatigue safety factor')
legend('Fails', 'Passes', 'Target', 'Location', 'northwest'); grid on
theme(gcf, "light")



